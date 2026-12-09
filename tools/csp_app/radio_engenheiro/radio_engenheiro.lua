-- Rádio do engenheiro (pedido 31, ADR 0020; pedido 35, ADR 0021).
--
-- Cinco janelas, cada uma ligada e desligada na barra de apps do jogo (manifest.ini):
--
--   * o rádio (`janela`): a cada 0,3 s, pede ao backend local as mensagens novas
--     (/api/radio/mensagens) e mostra o cartão por alguns segundos, com a vinheta e a
--     voz. Com o backend fora do ar, mostra um indicador discreto; se a API do CSP
--     não tiver o que o app usa, avisa uma vez e fica calado;
--   * o minimapa (`minimapa`, pedido 35, Parte E): a pista tratada, o carro (lido do
--     jogo a cada quadro), o fantasma da referência escolhida na Coleta (pelo tempo da
--     volta), a diferença ao vivo e as curvas da última análise;
--   * o mapa aproximado (`aproximado`, pedido 35, depois do teste no jogo): a vista de
--     perto da tela Volta ("fantasma por curva"). A câmera segue o carro e gira com a
--     pista; a pista detalhada (asfalto, pintura e zebras) é uma imagem desenhada uma vez
--     (`pista_detalhada.png`); por cima, o seu traçado e o do fantasma, pintados pelo
--     pedal, o carro, o fantasma, o nome das curvas e a diferença;
--   * o replay da curva (`replay`, pedido 36, Parte E): a curva citada pelo rádio, vista de
--     cima, com a sua linha e a da referência, os dois carros, as freadas, as mínimas, o
--     traçado e o tempo perdido. Na reta, junto com a fala; nos boxes, as voltas da sessão
--     para estudar (pedido 45): a janela abre sozinha, com a lista das voltas, a grade e o botão
--     "Abrir no app", que só faz um pedido ao backend local;
--   * o engenheiro (`engenheiro`, pedido 52, ADR 0033): a ficha da curva de foco no texto do nível escolhido, a
--     conferência do foco depois da linha, "Esperando uma volta que conte" sem foco e, na volta lenta, a lista
--     inteira; no pé, as chaves (ligado, nível, escopo e treino; app 0.10.0, decisões de 22/11); com ela aberta,
--     a marca do ponto de frenagem do foco no asfalto (ou a contagem 3-2-1, se o CSP não tiver a API). A ficha, os
--     lembretes e as contagens de três bipes tocam pelo `s` do carro, com a janela aberta ou não.
--
-- A voz tem três caminhos, um depois do outro (pedido 35, Parte B): a URL do backend;
-- o arquivo que o backend grava em data/radio/audio/; e o áudio baixado para a
-- subpasta `voz` da pasta do app, que o próprio app limpa ao abrir. O app começa pelo
-- caminho que tocou da última vez e escreve uma linha no log do CSP por mensagem.
--
-- O que não faz: não muda o carro, os controles nem o jogo. Desenha na pista só a marca do engenheiro
-- (pedido 52; ADR 0021, atualização de 15/11).
-- Só grava dentro da pasta dele: a subpasta `voz` (ADR 0021, item 6).

local BACKEND = 'http://127.0.0.1:8000'
local PERIODO_S = 0.3
local CARTAO_MINIMO_S = 5
local CARTAO_DA_ANALISE_S = 12      -- a análise traz uma linha por curva para ler
local FOLGA_DEPOIS_DA_VOZ_S = 2.5
local MENSAGEM_VELHA_S = 20         -- com o cartão desligado, a mensagem que esperou isto fica para trás
local AVISO_S = 10
local MAXIMO_DE_PEDIDOS = 2         -- o web.get do CSP aceita no máximo dois pedidos de uma vez

-- O volume do rádio, de 0 a 1: o volume do player do CSP. O som sai pelo áudio do
-- jogo (FMOD), então o volume geral do Assetto Corsa ainda vale por cima deste. Em 1,
-- a voz toca como o backend gravou; abaixe (por exemplo, para 0.6) se ela cobrir
-- demais o motor, ou suba o volume geral do jogo se ela ficar baixa.
local VOLUME_DO_RADIO = 1.0

-- A voz: os três caminhos, na ordem em que são tentados.
local CAMINHOS_DA_VOZ = { 'url', 'arquivo', 'baixado' }
local ESPERA_PARA_TOCAR_S = 2.5     -- sem tocar nesse tempo, o app passa ao caminho seguinte
local ESPERA_NA_PRIMEIRA_S = 5      -- na primeira mensagem, o CSP ainda pode estar carregando o Media Foundation
local ESPERA_DO_DOWNLOAD_S = 4

-- O minimapa.
local TOPO_DO_MINIMAPA = 40         -- a faixa de cima: a diferença, a da melhor volta (pedido 45) ou o aviso
local MARGEM_DO_MINIMAPA = 12
local DIFERENCA_MAXIMA_S = 20       -- mais que isto é a linha (o relógio do jogo ainda na volta anterior)
local LONGE_DA_REFERENCIA_M = 60    -- mais longe que isto da volta de referência (os boxes): sem diferença
local FPS_AMOSTRA_S = 1             -- o FPS do jogo lido a cada 1 s...
local FPS_REGISTRO_S = 10           -- ...e registrado no log a cada 10 s, com os mapas ligados ou desligados

-- O mapa aproximado, como a vista "fantasma por curva" da tela Volta.
local ZOOM_INICIAL_M = 120          -- o que cabe no lado menor da janela (a tela Volta abre com 150 m)
local ZOOM_MINIMO_M = 50            -- a roda do mouse, com o ponteiro sobre a janela, aproxima até isto...
local ZOOM_MAXIMO_M = 400           -- ...e afasta até isto
local CENTRO_VERTICAL = 0.62        -- o carro um pouco abaixo do meio: dá para ver mais da pista à frente
local GIRO_S = 0.15                 -- quanto a câmera demora para acompanhar a direção da pista
local RASTRO_PASSO_M = 1.5          -- o seu traçado: um ponto a cada 1,5 m...
local RASTRO_PERIODO_S = 0.05       -- ...lidos do jogo 20 vezes por segundo
local SALTO_M = 20                  -- mais que isto entre dois pontos (os boxes, um reset): o traço não liga

local CORES = {
  fundo = rgbm(0.031, 0.035, 0.043, 0.9),
  painel = rgbm(0.031, 0.035, 0.043, 0.62),
  vermelho = rgbm(0.882, 0.024, 0.0, 1),
  texto = rgbm(0.949, 0.957, 0.961, 1),
  apoio = rgbm(0.72, 0.76, 0.80, 1),
  fraco = rgbm(0.55, 0.59, 0.63, 1),
  -- As da tela Volta (frontend/src/theme/tokens.css): o carro é "você" e o fantasma é "fantasma".
  voce = rgbm(1, 1, 1, 1),
  fantasma = rgbm(0.914, 0.929, 0.949, 0.9),
  fantasmaMiolo = rgbm(0.031, 0.035, 0.043, 0.6),
  pista = rgbm(0.165, 0.184, 0.212, 1),       -- --pista-desenho (#2a2f36)
  borda = rgbm(0.914, 0.929, 0.949, 0.35),
  perda = rgbm(1.0, 0.635, 0.29, 1),          -- --perda (#ffa24a)
  ganho = rgbm(0.435, 0.608, 1.0, 1),         -- --ganho (#6f9bff)
  fundoDoMapa = rgbm(0.067, 0.071, 0.078, 0.92),
  branco = rgbm(1, 1, 1, 1),
  rotulo = rgbm(0.914, 0.929, 0.949, 0.75),
  contorno = rgbm(0.914, 0.929, 0.949, 0.6),  -- o contorno do asfalto no minimapa
  faixaDoTexto = rgbm(0.067, 0.071, 0.078, 0.78),
}
-- O traçado pintado pelo pedal, como a tela Volta: 0 = parcial ou sem pedal, 1 = acelerador cheio, 2 = freio.
local CORES_DO_PEDAL = {
  [0] = rgbm(0.961, 0.773, 0.259, 1),        -- --parcial (#f5c542)
  [1] = rgbm(0.239, 0.863, 0.518, 1),        -- --acelerador (#3ddc84)
  [2] = rgbm(1.0, 0.353, 0.373, 1),          -- --freio (#ff5a5f)
}
local TAG = { coach = 'RÁDIO', resumo = 'VOLTA', analise = 'ANÁLISE', teste = 'TESTE', curva = 'CURVA', aviso = 'ENGENHEIRO' }

local function log(texto)
  if ac ~= nil and ac.log ~= nil then
    ac.log('[radio_engenheiro] ' .. texto)
  end
end

local function decimal(valor, casas)
  local s = string.format('%.' .. tostring(casas) .. 'f', valor)
  return (s:gsub('%.', ','))
end

-- A API que o app usa, conferida uma vez ao abrir. Confere só se existe: no CSP,
-- várias funções são nativas (FFI) e o `type()` delas é 'cdata', e não 'function'.
-- No teste no jogo de 18/10, conferir 'function' calou o app com a API inteira lá.
local function existe(tabela, nome)
  return tabela ~= nil and tabela[nome] ~= nil
end

local function conferir(usadas)
  local f = {}
  for _, u in ipairs(usadas) do
    if not existe(u[1], u[3]) then f[#f + 1] = u[2] .. '.' .. u[3] end
  end
  return f
end

local FALTA = conferir({
  { web, 'web', 'get' }, { web, 'web', 'timeouts' }, { JSON, 'JSON', 'parse' },
  { ui, 'ui', 'MediaPlayer' }, { ui, 'ui', 'dwriteDrawText' }, { ui, 'ui', 'dwriteDrawTextClipped' },
  { ui, 'ui', 'drawRectFilled' }, { ui, 'ui', 'windowSize' }, { os, 'os', 'preciseClock' }, { ac, 'ac', 'log' },
})
if setInterval == nil then FALTA[#FALTA + 1] = 'setInterval' end
-- O minimapa e o terceiro caminho da voz usam mais; sem isto, só eles ficam de fora.
local FALTA_NO_MINIMAPA = conferir({
  { ui, 'ui', 'ExtraCanvas' }, { ui, 'ui', 'drawImage' }, { ui, 'ui', 'pathClear' }, { ui, 'ui', 'pathLineTo' },
  { ui, 'ui', 'pathStroke' }, { ui, 'ui', 'drawLine' }, { ui, 'ui', 'drawCircle' }, { ui, 'ui', 'drawCircleFilled' },
  { ac, 'ac', 'getCar' }, { ac, 'ac', 'getSim' },
})
local FALTA_NA_PASTA = conferir({
  { ac, 'ac', 'getFolder' }, { ac, 'ac', 'FolderID' }, { io, 'io', 'load' }, { io, 'io', 'save' },
  { io, 'io', 'createDir' }, { io, 'io', 'scanDir' }, { io, 'io', 'deleteFile' }, { io, 'io', 'fileExists' },
})

local FALTA_NO_APROXIMADO = conferir({
  { ui, 'ui', 'drawImageQuad' }, { ui, 'ui', 'isImageReady' }, { ui, 'ui', 'drawTriangleFilled' },
  { ui, 'ui', 'windowHovered' }, { ui, 'ui', 'mouseWheel' },
})

local CALADO = #FALTA > 0
local MINIMAPA = not CALADO and #FALTA_NO_MINIMAPA == 0
local APROXIMADO = MINIMAPA and #FALTA_NO_APROXIMADO == 0
local ALINHAR_NO_INICIO = ui ~= nil and ui.Alignment ~= nil and ui.Alignment.Start or nil

-- A pasta do app (onde o instalar.ps1 o copiou) e a subpasta da voz baixada.
local PASTA = nil
local PASTA_DA_VOZ = nil
if not CALADO and #FALTA_NA_PASTA == 0 then
  local ok, pasta = pcall(ac.getFolder, ac.FolderID.ScriptOrigin)
  if ok and type(pasta) == 'string' and pasta ~= '' then
    PASTA = pasta
    PASTA_DA_VOZ = pasta .. '\\voz'
  end
end

-- O relógio do app: o do CSP ou, se ele faltar (o app calado), a soma dos dt dos quadros.
local somaDosQuadros = 0
local abertoEm = nil

local function relogio()
  if os.preciseClock ~= nil then
    return os.preciseClock()
  end
  return somaDosQuadros
end

local estado = {
  desde = 0,
  instancia = nil,
  primeira = true,
  pedindo = false,
  fora = false,
  avisouFora = false,
  fila = {},
  atual = nil,
  inicio = 0,
  ateQuando = 0,
  player = nil,
}

local mini = {
  pista = nil,             -- {origem, contornos = {{{x, z}, ...}, ...}}: o contorno do asfalto tratado
  linhaDoS0 = nil,         -- a marca da linha do s = 0: {{x, z}, {x, z}}
  origem = nil,            -- 'backend' ou 'arquivo do app'
  referencia = nil,        -- {tipo, tempoNaLinhaDoJogoS, pontos = {{x, z, t}, ...}}
  curvas = {},
  rotulos = {},            -- o nome das 14 curvas e onde ele vai: {curva, x, z}
  imagem = nil,            -- a pista detalhada: {arquivo, x0, y0, pxPorMetro, largura, altura}
  motivo = nil,
  versao = nil,            -- a versão que o rádio anunciou quando o app baixou o minimapa
  baixando = false,
  proximaTentativa = 0,
  avisouFalha = false,
  canvas = nil,
  desenhado = nil,
  tamanho = nil,
  mudouEm = nil,
  k = 1, ox = 0, oy = 0,
  ultimoQuadro = -100,
  voltas = nil,
  tempoAnterior = nil,
  desdeALinha = false,
  iFantasma = 1,
  iCarro = nil,
  diferenca = nil,
  mostrada = nil,
  mostradaEm = 0,
  melhor = nil,            -- pedido 45: a melhor volta da sessão: {volta, pontos = {{x, z, t}, ...}}
  melhorVolta = nil,       -- o número que o rádio anunciou
  baixandoMelhor = false,
  iMelhor = nil,
  difMelhor = nil,
}

-- ── conversa com o backend (no máximo dois pedidos de uma vez) ──────────

local rede = { emVoo = 0, fila = {} }

local function bombear()
  while rede.emVoo < MAXIMO_DE_PEDIDOS and #rede.fila > 0 do
    local p = table.remove(rede.fila, 1)
    rede.emVoo = rede.emVoo + 1
    local function aoResponder(err, resposta)
      rede.emVoo = rede.emVoo - 1
      local okCb, erro = pcall(p.cb, err, resposta)
      if not okCb then log('erro: ' .. tostring(erro)) end
      bombear()
    end
    local ok
    if p.corpo then
      ok = pcall(web.post, p.url, { ['Content-Type'] = 'application/json' }, p.corpo, aoResponder)
    else
      ok = pcall(web.get, p.url, aoResponder)
    end
    if not ok then
      rede.emVoo = rede.emVoo - 1
      pcall(p.cb, 'o web.get recusou o pedido', nil)
    end
  end
end

local function pedirAoBackend(url, cb, corpo)
  rede.fila[#rede.fila + 1] = { url = url, cb = cb, corpo = corpo }
  bombear()
end

-- ── o minimapa: o que vem do backend (ou da pasta do app) ───────────────

local function lerAPistaDoApp()
  if not PASTA then return end
  local ok, texto = pcall(io.load, PASTA .. '\\pista.json')
  if not ok or type(texto) ~= 'string' then return end
  local okJ, dados = pcall(JSON.parse, texto)
  if okJ and type(dados) == 'table' and type(dados.pista) == 'table' and type(dados.pista.contornos) == 'table' then
    mini.pista = dados.pista
    mini.comprimento = tonumber(dados.comprimentoM) or mini.comprimento
    mini.linhaDoS0 = type(dados.linhaDoS0) == 'table' and dados.linhaDoS0 or nil
    mini.origem = 'arquivo do app'
    mini.desenhado = nil
    if type(dados.curvas) == 'table' then mini.rotulos = dados.curvas end
    if type(dados.imagem) == 'table' and type(dados.imagem.arquivo) == 'string' then
      mini.imagem = dados.imagem
      mini.imagem.caminho = PASTA .. '\\' .. dados.imagem.arquivo
    end
  end
end

local function baixarOMinimapa(versao)
  if not MINIMAPA or mini.baixando or relogio() < mini.proximaTentativa then return end
  mini.baixando = true
  pedirAoBackend(BACKEND .. '/api/radio/minimapa', function(err, r)
    mini.baixando = false
    local ok, dados = false, nil
    if not err and r and r.status == 200 then
      ok, dados = pcall(JSON.parse, r.body)
    end
    if not ok or type(dados) ~= 'table' then
      mini.proximaTentativa = relogio() + 5
      if not mini.avisouFalha then
        log('minimapa: o backend não entregou o minimapa (' .. tostring(err or (r and r.status)) .. '); tenta de novo a cada 5 s')
        mini.avisouFalha = true
      end
      return
    end
    mini.versao = versao
    if dados.disponivel == false or type(dados.pista) ~= 'table' or type(dados.pista.contornos) ~= 'table' then
      mini.motivo = tostring(dados.motivo or 'o backend não tem o minimapa')
      log('minimapa: ' .. mini.motivo)
      return
    end
    mini.pista = dados.pista
    mini.comprimento = tonumber(dados.comprimentoM) or mini.comprimento
    mini.linhaDoS0 = type(dados.linhaDoS0) == 'table' and dados.linhaDoS0 or mini.linhaDoS0
    mini.origem = 'backend'
    mini.referencia = type(dados.referencia) == 'table' and type(dados.referencia.pontos) == 'table'
      and dados.referencia or nil
    mini.curvas = type(dados.curvasDaAnalise) == 'table' and dados.curvasDaAnalise or {}
    if type(dados.curvas) == 'table' and #dados.curvas > 0 then mini.rotulos = dados.curvas end
    mini.motivo = mini.referencia == nil and 'o coach não tem a volta de referência' or nil
    mini.iFantasma, mini.iCarro = 1, nil
    mini.desenhado = nil
    local pontos = mini.referencia and #mini.referencia.pontos or 0
    log('minimapa: baixado (' .. tostring(versao) .. '); referência com ' .. pontos .. ' pontos; '
      .. #mini.curvas .. ' curva(s) da análise')
  end)
end

-- Pedido 45 (C.4): a melhor volta da sessão, para a diferença ao vivo no minimapa. Um backend sem a
-- rota nem anuncia `melhorVolta`: a diferença fica só a de sempre.
local function baixarAMelhor(numero)
  if mini.baixandoMelhor then return end
  mini.baixandoMelhor = true
  pedirAoBackend(BACKEND .. '/api/radio/melhor', function(err, r)
    mini.baixandoMelhor = false
    if err or not r or r.status ~= 200 then return end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and dados.disponivel and type(dados.pontos) == 'table' then
      mini.melhor = dados
      mini.melhorVolta = numero
      mini.iMelhor = nil
    end
  end)
end

local function receber(err, resposta)
  estado.pedindo = false
  if err or not resposta or resposta.status ~= 200 then
    estado.fora = true
    if not estado.avisouFora then
      log('o backend não respondeu em ' .. BACKEND)
      estado.avisouFora = true
    end
    return
  end
  estado.fora = false
  local ok, dados = pcall(JSON.parse, resposta.body)
  if not ok or type(dados) ~= 'table' then
    return
  end
  local mensagens = type(dados.mensagens) == 'table' and dados.mensagens or {}
  if estado.primeira then
    -- Ao abrir, o que já tinha sido dito fica para trás.
    estado.primeira = false
  else
    -- Mensagens novas (ou todas, se o backend reiniciou: outra instância).
    local t = relogio()
    for _, m in ipairs(mensagens) do
      m.recebidaEm = t
      estado.fila[#estado.fila + 1] = m
    end
  end
  estado.instancia = dados.instancia
  estado.desde = tonumber(dados.ultimoId) or estado.desde
  -- O minimapa é baixado de novo quando a referência ou a análise mudam.
  local versao = tostring(dados.minimapaVersao or 'sem versão')
  if MINIMAPA and versao ~= mini.versao then
    baixarOMinimapa(versao)
  end
  local melhor = tonumber(dados.melhorVolta)
  if MINIMAPA and melhor and melhor ~= mini.melhorVolta then
    baixarAMelhor(melhor)
  elseif MINIMAPA and not melhor then
    mini.melhor, mini.melhorVolta, mini.difMelhor = nil, nil, nil   -- outra sessão
  end
end

local function pedir()
  if CALADO or estado.pedindo then
    return
  end
  estado.pedindo = true
  local url = BACKEND .. '/api/radio/mensagens?desde=' .. tostring(estado.desde)
  if type(estado.instancia) == 'string' then
    url = url .. '&instancia=' .. estado.instancia
  end
  pedirAoBackend(url, receber)
end

-- ── a voz: três caminhos, um depois do outro ────────────────────────────

local voz = { funciona = nil, tentativa = nil, ultimoBaixado = nil, jaTocou = false }

local function limparAVoz()
  if not PASTA_DA_VOZ then return end
  pcall(io.createDir, PASTA_DA_VOZ)
  local ok, nomes = pcall(io.scanDir, PASTA_DA_VOZ, '*.wav')
  if ok and type(nomes) == 'table' then
    for _, nome in ipairs(nomes) do
      pcall(io.deleteFile, PASTA_DA_VOZ .. '\\' .. nome)
    end
  end
end

local function lerOCaminhoGuardado()
  if not PASTA_DA_VOZ then return end
  local ok, texto = pcall(io.load, PASTA_DA_VOZ .. '\\caminho.txt')
  if not ok or type(texto) ~= 'string' then return end
  local nome = texto:match('^%s*(%a+)')
  for _, c in ipairs(CAMINHOS_DA_VOZ) do
    if c == nome then voz.funciona = c end
  end
end

local function guardarOCaminho(caminho)
  if voz.funciona == caminho then return end
  voz.funciona = caminho
  if PASTA_DA_VOZ then pcall(io.save, PASTA_DA_VOZ .. '\\caminho.txt', caminho) end
end

local function oPlayer()
  if not estado.player then
    local ok, player = pcall(ui.MediaPlayer, nil, { use3D = false, reverbResponse = false })
    if ok and player then estado.player = player end
  end
  return estado.player
end

local function tocarDe(fonte)
  local player = oPlayer()
  if not player then
    return false, 'o CSP não criou o player'
  end
  local ok, erro = pcall(function()
    player:setSource(fonte)
    player:setVolume(VOLUME_DO_RADIO)
    player:setAutoPlay(true)
    player:play()
  end)
  if not ok then
    return false, tostring(erro)
  end
  return true
end

-- O caminho que tocou da última vez vem primeiro; depois, os outros na ordem.
local function ordemDaVoz()
  local ordem = {}
  if voz.funciona then ordem[1] = voz.funciona end
  for _, c in ipairs(CAMINHOS_DA_VOZ) do
    if c ~= voz.funciona then ordem[#ordem + 1] = c end
  end
  return ordem
end

local function terminarSemVoz(a)
  log('voz: falhou: ' .. table.concat(a.falhas, '; ') .. ' (mensagem ' .. tostring(a.m.id) .. ')')
  voz.tentativa = nil
  pcall(function() estado.player:pause() end)
end

local proximoCaminho

local function falhar(a, motivo)
  a.falhas[#a.falhas + 1] = a.caminho .. ': ' .. motivo
  proximoCaminho(a)
end

proximoCaminho = function(a)
  if voz.tentativa ~= a then return end
  a.k = a.k + 1
  local caminho = a.ordem[a.k]
  if not caminho then
    terminarSemVoz(a)
    return
  end
  a.caminho = caminho
  a.inicio = relogio()
  a.fonte = nil
  a.baixando = false
  local m = a.m
  if caminho == 'url' then
    local ok, erro = tocarDe(BACKEND .. m.audio)
    if ok then a.fonte = BACKEND .. m.audio else falhar(a, erro) end
  elseif caminho == 'arquivo' then
    local arquivo = m.audioArquivo
    if type(arquivo) ~= 'string' or arquivo == '' then
      return falhar(a, 'o backend não mandou o caminho do arquivo')
    end
    local okE, existeOArquivo = pcall(io.fileExists, arquivo)
    if okE and existeOArquivo == false then
      return falhar(a, 'o app não enxerga ' .. arquivo)
    end
    local ok, erro = tocarDe(arquivo)
    if ok then a.fonte = arquivo else falhar(a, erro) end
  else
    if not PASTA_DA_VOZ then
      return falhar(a, 'sem a subpasta voz (a API do CSP não tem ' .. table.concat(FALTA_NA_PASTA, ', ') .. ')')
    end
    a.baixando = true
    pedirAoBackend(BACKEND .. m.audio, function(err, r)
      if voz.tentativa ~= a or a.caminho ~= 'baixado' then return end
      a.baixando = false
      if err or not r or r.status ~= 200 or type(r.body) ~= 'string' then
        return falhar(a, 'o download falhou (' .. tostring(err or (r and r.status)) .. ')')
      end
      local arquivo = PASTA_DA_VOZ .. '\\' .. tostring(m.id) .. '.wav'
      local okSalvar, salvou = pcall(io.save, arquivo, r.body)
      if not okSalvar or not salvou then
        return falhar(a, 'não gravou ' .. arquivo)
      end
      a.inicio = relogio()
      local ok, erro = tocarDe(arquivo)
      if not ok then
        return falhar(a, erro)
      end
      a.fonte = arquivo
      if voz.ultimoBaixado and voz.ultimoBaixado ~= arquivo then
        pcall(io.deleteFile, voz.ultimoBaixado)
      end
      voz.ultimoBaixado = arquivo
    end)
  end
end

local function falar(m)
  local antiga = voz.tentativa
  if antiga then
    antiga.falhas[#antiga.falhas + 1] = tostring(antiga.caminho) .. ': interrompida pela mensagem seguinte'
    terminarSemVoz(antiga)
  end
  if type(m.audio) ~= 'string' then
    log('voz: falhou: a mensagem ' .. tostring(m.id) .. ' veio sem áudio (a voz do Windows no backend)')
    return
  end
  local a = { m = m, ordem = ordemDaVoz(), k = 0, falhas = {},
              espera = voz.jaTocou and ESPERA_PARA_TOCAR_S or ESPERA_NA_PRIMEIRA_S }
  voz.tentativa = a
  proximoCaminho(a)
end

-- A cada quadro: tocou quando a posição do áudio anda (e não passa do tempo desde o
-- começo da tentativa, para não confundir com a posição da mensagem anterior).
local function acompanharAVoz(t)
  local a = voz.tentativa
  if not a then return end
  if a.fonte then
    local ok, posicao = pcall(function() return estado.player:currentTime() end)
    if ok and type(posicao) == 'number' and posicao > 0.05 and posicao < t - a.inicio + 0.5 then
      local antes = #a.falhas > 0 and (' (antes: ' .. table.concat(a.falhas, '; ') .. ')') or ''
      log('voz: ' .. a.caminho .. ' tocou' .. antes)
      guardarOCaminho(a.caminho)
      voz.jaTocou = true
      voz.tentativa = nil
      if estado.atual == a.m then
        estado.ateQuando = math.max(estado.ateQuando, t + (tonumber(a.m.duracaoS) or 3) + FOLGA_DEPOIS_DA_VOZ_S)
      end
      return
    end
  end
  if a.baixando then
    if t - a.inicio > ESPERA_DO_DOWNLOAD_S then
      a.baixando = false
      falhar(a, 'o download não terminou em ' .. ESPERA_DO_DOWNLOAD_S .. ' s')
    end
  elseif t - a.inicio > a.espera then
    falhar(a, 'não tocou em ' .. decimal(a.espera, 1) .. ' s')
  end
end

-- Pedido 36: o replay da curva começa junto com o cartão (definido mais abaixo, na seção do replay).
local comecarReplay

local function avancar(t)
  if estado.atual and t < estado.ateQuando then
    return
  end
  estado.atual = nil
  local proxima = table.remove(estado.fila, 1)
  while proxima and t - (proxima.recebidaEm or t) > MENSAGEM_VELHA_S do
    proxima = table.remove(estado.fila, 1)
  end
  if not proxima then
    return
  end
  estado.atual = proxima
  estado.inicio = t
  local minimo = proxima.origem == 'analise' and CARTAO_DA_ANALISE_S or CARTAO_MINIMO_S
  estado.ateQuando = t + math.max(minimo, (tonumber(proxima.duracaoS) or 3) + FOLGA_DEPOIS_DA_VOZ_S)
  falar(proxima)
  if comecarReplay then comecarReplay(proxima, t) end
end

-- ── o cartão ────────────────────────────────────────────────────────────

local function comAlfa(cor, alfa)
  return rgbm(cor.r, cor.g, cor.b, cor.mult * alfa)
end

local function corte(texto, limite)
  texto = tostring(texto or '')
  if #texto <= limite then
    return texto
  end
  return texto:sub(1, limite - 1) .. '…'
end

local function caixa(texto, tamanhoDaFonte, p1, p2, cor)
  ui.dwriteDrawTextClipped(tostring(texto or ''), tamanhoDaFonte, p1, p2, ALINHAR_NO_INICIO, ALINHAR_NO_INICIO, true, cor)
end

local function desenharCartao(m, alfa, tamanho)
  local w = tamanho.x
  local linhas = type(m.linhas) == 'table' and #m.linhas > 0 and m.linhas or nil
  local h = 118
  if linhas then
    h = 104 + 38 * math.min(#linhas, 2) + 6
  end
  ui.drawRectFilled(vec2(0, 0), vec2(w, h), comAlfa(CORES.fundo, alfa), 10)
  ui.drawRectFilled(vec2(0, 0), vec2(6, h), comAlfa(CORES.vermelho, alfa), 3)
  ui.dwriteDrawText(TAG[m.origem] or 'RÁDIO', 13, vec2(20, 10), comAlfa(CORES.vermelho, alfa))
  ui.dwriteDrawText(corte(m.titulo, 52), 22, vec2(20, 28), comAlfa(CORES.texto, alfa))
  if linhas then
    -- A análise: o resumo em até duas linhas e uma linha por curva, com as diferenças.
    caixa(m.texto, 16, vec2(20, 58), vec2(w - 14, 100), comAlfa(CORES.texto, alfa))
    for i = 1, math.min(#linhas, 2) do
      local y = 104 + 38 * (i - 1)
      caixa(linhas[i], 13, vec2(20, y), vec2(w - 14, y + 36), comAlfa(CORES.apoio, alfa))
    end
    return
  end
  -- Pedido 45: o cartão traz todos os números: o texto pode ir a duas linhas.
  caixa(m.texto, 15, vec2(20, 56), vec2(w - 14, 94), comAlfa(CORES.texto, alfa))
  if type(m.detalhe) == 'string' and m.detalhe ~= '' then
    ui.dwriteDrawText(corte(m.detalhe, 90), 13, vec2(20, 96), comAlfa(CORES.apoio, alfa))
  end
end

local function desenharAviso(texto, tamanho)
  if ui.drawRectFilled ~= nil then
    ui.drawRectFilled(vec2(0, 0), vec2(tamanho.x, 56), CORES.fundo, 8)
  end
  if ui.dwriteDrawTextClipped ~= nil then
    caixa(texto, 13, vec2(14, 10), vec2(tamanho.x - 10, 52), CORES.apoio)
  elseif ui.dwriteDrawText ~= nil then
    ui.dwriteDrawText(corte(texto, 90), 13, vec2(14, 14), CORES.apoio)
  end
end

-- Chamada a cada quadro pela janela do rádio (manifest.ini, FUNCTION_MAIN).
function janela(dt)
  somaDosQuadros = somaDosQuadros + (tonumber(dt) or 0)
  local t = relogio()
  abertoEm = abertoEm or t
  local tamanho = ui.windowSize()
  if CALADO then
    -- O aviso fica os primeiros AVISO_S segundos depois de a janela abrir.
    if t - abertoEm < AVISO_S then
      desenharAviso('Rádio do engenheiro: esta versão do CSP não tem ' .. table.concat(FALTA, ', ') .. '.', tamanho)
    end
    return
  end
  avancar(t)
  acompanharAVoz(t)
  if estado.fora then
    -- Discreto: um ponto apagado e duas palavras, no rodapé da janela.
    ui.drawRectFilled(vec2(10, tamanho.y - 16), vec2(18, tamanho.y - 8), CORES.fraco, 4)
    ui.dwriteDrawText('rádio sem backend', 12, vec2(24, tamanho.y - 20), CORES.fraco)
  end
  local m = estado.atual
  if not m then
    return
  end
  local alfa = math.max(0, math.min(1, (t - estado.inicio) / 0.25, (estado.ateQuando - t) / 0.6))
  desenharCartao(m, alfa, tamanho)
end

-- ── o minimapa: a pista desenhada uma vez ───────────────────────────────

-- Pedido 36, Parte D.1: a parte da janela que está na tela. Uma janela posta na borda
-- da tela fica com um pedaço para fora, e o desenho que encaixava na janela inteira saía
-- cortado. As medidas usam a posição da janela e o tamanho da tela da interface do CSP
-- (as mesmas unidades, já com a escala da interface).
local function areaVisivel(W, H)
  local x0, y0, x1, y1 = 0, 0, W, H
  local okP, pos = pcall(ui.windowPos)
  local okU, estadoUi = pcall(ac.getUI)
  if okP and pos and okU and estadoUi and estadoUi.windowSize then
    local tela = estadoUi.windowSize
    x0, y0 = math.max(0, -pos.x), math.max(0, -pos.y)
    x1, y1 = math.min(W, tela.x - pos.x), math.min(H, tela.y - pos.y)
    if x1 - x0 < 80 or y1 - y0 < 80 then x0, y0, x1, y1 = 0, 0, W, H end
  end
  return math.floor(x0), math.floor(y0), math.floor(x1), math.floor(y1)
end

-- Uma vez por janela, as medidas no log do CSP, para conferir no jogo o que corta.
local medidasRegistradas = {}
local function registrarAsMedidas(nome, W, H)
  if medidasRegistradas[nome] then return end
  medidasRegistradas[nome] = true
  local okP, pos = pcall(ui.windowPos)
  local okU, estadoUi = pcall(ac.getUI)
  local okC, cursor = pcall(ui.getCursor)
  local function par(v) return v and (decimal(v.x, 0) .. ' x ' .. decimal(v.y, 0)) or '?' end
  local x0, y0, x1, y1 = areaVisivel(W, H)
  log(nome .. ': janela ' .. decimal(W, 0) .. ' x ' .. decimal(H, 0) .. ' em ' .. par(okP and pos)
    .. '; tela ' .. par(okU and estadoUi and estadoUi.windowSize) .. ', escala ' .. decimal(okU and estadoUi and estadoUi.uiScale or 1, 2)
    .. '; cursor ' .. par(okC and cursor) .. '; visível de ' .. x0 .. ',' .. y0 .. ' a ' .. x1 .. ',' .. y1)
end

-- Desenha `corpo` com o recorte na janela inteira: o recorte padrão do ImGui tira uma faixa
-- das bordas (metade do espaçamento interno), como o app Mumble do próprio CSP evita.
local function naJanelaInteira(W, H, corpo, ...)
  local recorte = ui.pushClipRect ~= nil and ui.popClipRect ~= nil
  if recorte then ui.pushClipRect(vec2(0, 0), vec2(W, H), false) end
  local ok, erro = pcall(corpo, ...)
  if recorte then ui.popClipRect() end
  if not ok then error(erro, 0) end
end

-- A mesma orientação do mapa do app (frontend/src/volta/projecao.ts): base(x, z) = (z, −x).
local function naTela(x, z)
  return vec2(mini.ox + mini.k * z, mini.oy - mini.k * x)
end

local function ajustarAEscala(W, H)
  local x0, y0, x1, y1 = areaVisivel(W, H)
  local umin, umax, vmin, vmax = math.huge, -math.huge, math.huge, -math.huge
  for _, contorno in ipairs(mini.pista.contornos) do
    for _, q in ipairs(contorno) do
      local u, v = q[2], -q[1]
      umin, umax = math.min(umin, u), math.max(umax, u)
      vmin, vmax = math.min(vmin, v), math.max(vmax, v)
    end
  end
  local largura = (x1 - x0) - 2 * MARGEM_DO_MINIMAPA
  local altura = (y1 - y0) - 2 * MARGEM_DO_MINIMAPA - TOPO_DO_MINIMAPA
  local k = math.min(largura / math.max(umax - umin, 1), altura / math.max(vmax - vmin, 1))
  mini.k = k
  mini.ox = x0 + MARGEM_DO_MINIMAPA + (largura - k * (umax - umin)) / 2 - k * umin
  mini.oy = y0 + MARGEM_DO_MINIMAPA + TOPO_DO_MINIMAPA + (altura - k * (vmax - vmin)) / 2 - k * vmin
  mini.visivel = { x0, y0, x1, y1 }
end

-- ADR 0033, decisoes de 02/12 a tarde, item 6: o nome de cada curva para fora dela, com uma seta curta ate o apice;
-- o rotulo e afastado em passos ate nao cobrir a pista (o contorno) nem outro rotulo e caber na janela.
mini.nomesNaPista = function()
  local caixas = {}
  local pontos = {}
  for _, contorno in ipairs(mini.pista.contornos) do
    for j = 1, #contorno, 2 do
      pontos[#pontos + 1] = naTela(contorno[j][1], contorno[j][2])
    end
  end
  local v = mini.visivel
  for _, c in ipairs(mini.rotulos or {}) do
    if type(c.apice) == 'table' and type(c.fora) == 'table' and c.nome then
      local texto = tostring(c.nome)
      local q = naTela(c.apice[1], c.apice[2])
      local q2 = naTela(c.apice[1] + c.fora[1] * 20, c.apice[2] + c.fora[2] * 20)
      local fx, fy = q2.x - q.x, q2.y - q.y
      local n = math.sqrt(fx * fx + fy * fy)
      if n < 1e-6 then fx, fy, n = 1, 0, 1 end
      fx, fy = fx / n, fy / n
      local okM, tam = pcall(ui.measureDWriteText, texto, 11)
      local w = (okM and tam and tam.x or #texto * 6) + 4
      local h = (okM and tam and tam.y or 13) + 2
      -- para fora primeiro; depois, girando para os dois lados; o primeiro lugar livre fica, senao o de menor custo
      local melhor, achou = nil, false
      for _, graus in ipairs({ 0, 25, -25, 50, -50, 75, -75, 105, -105 }) do
        local a = math.rad(graus)
        local dx, dy = fx * math.cos(a) - fy * math.sin(a), fx * math.sin(a) + fy * math.cos(a)
        for passo = 0, 14 do
          local d = 12 + passo * 6
          local cx, cy = q.x + dx * d, q.y + dy * d
          local x0 = dx < -0.3 and cx - w or (dx > 0.3 and cx or cx - w / 2)
          local y0 = dy < -0.3 and cy - h or (dy > 0.3 and cy or cy - h / 2)
          local custo = passo * 0.5 + math.abs(graus) / 25
          local base = custo
          if x0 < v[1] + 2 or y0 < v[2] + TOPO_DO_MINIMAPA or x0 + w > v[3] - 2 or y0 + h > v[4] - 2 then
            custo = custo + 1e6
          end
          for _, b in ipairs(caixas) do
            if x0 < b[3] and x0 + w > b[1] and y0 < b[4] and y0 + h > b[2] then custo = custo + 1000 end
          end
          for _, p in ipairs(pontos) do
            if p.x > x0 - 2 and p.x < x0 + w + 2 and p.y > y0 - 2 and p.y < y0 + h + 2 then custo = custo + 20 end
          end
          if not melhor or custo < melhor[1] then melhor = { custo, x0, y0, cx, cy, dx, dy } end
          if custo == base then achou = true break end
        end
        if achou then break end
      end
      if melhor then
        local x0, y0, cx, cy, dx, dy = melhor[2], melhor[3], melhor[4], melhor[5], melhor[6], melhor[7]
        ui.drawLine(vec2(cx - dx * 3, cy - dy * 3), vec2(q.x + dx * 4, q.y + dy * 4), CORES.rotulo, 1.2)
        ui.drawCircleFilled(vec2(q.x + dx * 4, q.y + dy * 4), 1.8, CORES.rotulo, 8)
        ui.dwriteDrawText(texto, 11, vec2(x0 + 2, y0 + 1), CORES.rotulo)
        caixas[#caixas + 1] = { x0, y0, x0 + w, y0 + h }
      end
    end
  end
end

local function desenharAPista(W, H)
  if mini.canvas then
    pcall(function() mini.canvas:dispose() end)
    mini.canvas = nil
  end
  local ok, canvas = pcall(ui.ExtraCanvas, vec2(W, H))
  if not ok or not canvas then
    return
  end
  mini.canvas = canvas
  ajustarAEscala(W, H)
  canvas:clear(rgbm(0, 0, 0, 0))
  canvas:update(function()
    ui.drawRectFilled(vec2(0, 0), vec2(W, H), CORES.painel, 10)
    -- O contorno do asfalto tratado (o de fora, o do miolo, as áreas de escape e dos boxes).
    for _, contorno in ipairs(mini.pista.contornos) do
      ui.pathClear()
      for _, q in ipairs(contorno) do
        ui.pathLineTo(naTela(q[1], q[2]))
      end
      ui.pathStroke(CORES.contorno, true, 1.6)
    end
    -- A marca da linha do s = 0 e as curvas da última análise.
    local l = mini.linhaDoS0
    if l and l[1] and l[2] then
      ui.drawLine(naTela(l[1][1], l[1][2]), naTela(l[2][1], l[2][2]), CORES.texto, 2)
    end
    for _, c in ipairs(mini.curvas) do
      local q = naTela(tonumber(c.x) or 0, tonumber(c.z) or 0)
      ui.drawCircle(q, 7, CORES.perda, 16, 2)
      -- O nome do lado de dentro quando a marca está perto da borda direita.
      local nx = q.x + 9 + 26 > mini.visivel[3] and q.x - 9 - 26 or q.x + 9
      ui.dwriteDrawText(tostring(c.curva), 11, vec2(nx, q.y - 7), CORES.perda)
    end
    pcall(mini.nomesNaPista)
  end)
  mini.desenhado = tostring(mini.versao) .. '|' .. tostring(mini.origem)
  mini.tamanho = W .. 'x' .. H .. '|' .. table.concat(mini.visivel, ',')
end

-- ── o minimapa: o fantasma e a diferença ────────────────────────────────

-- O cronômetro do jogo zera na linha do jogo, 1,463 m depois do s = 0 (pedido 33); o
-- tempo da referência conta desde o s = 0. O backend manda o tempo da referência
-- nesse ponto (`tempoNaLinhaDoJogoS`), e o app soma: tempo da referência = cronômetro
-- do jogo + tempoNaLinhaDoJogoS.
local function acompanharAVolta()
  local ok, carro = pcall(ac.getCar, 0)
  if not ok or not carro then return end
  local voltas = tonumber(carro.lapCount) or 0
  local tempo = tonumber(carro.lapTimeMs) or 0
  if mini.voltas ~= nil then
    if voltas > mini.voltas then
      mini.desdeALinha = true
      mini.iFantasma = 1
    elseif voltas < mini.voltas then
      mini.desdeALinha = false   -- a sessão recomeçou
      mini.diferenca = nil
    elseif mini.tempoAnterior and tempo + 5000 < mini.tempoAnterior then
      mini.desdeALinha = false   -- o cronômetro zerou no meio da volta (os boxes)
      mini.diferenca = nil
    end
  end
  mini.voltas = voltas
  mini.tempoAnterior = tempo
end

-- Onde o fantasma está: os pontos da referência têm o tempo desde o s = 0.
local function fantasmaEm(pontos, tRef)
  local n = #pontos
  if n < 2 then return nil end
  local i = mini.iFantasma
  if i < 1 or i >= n or pontos[i][3] > tRef then i = 1 end
  while i < n - 1 and pontos[i + 1][3] <= tRef do
    i = i + 1
  end
  mini.iFantasma = i
  local a, b = pontos[i], pontos[i + 1]
  local u = 0
  if b[3] > a[3] then u = math.max(0, math.min(1, (tRef - a[3]) / (b[3] - a[3]))) end
  return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
end

-- O tempo da referência no ponto dela mais perto do carro (projetado no segmento).
local function melhorEntre(pontos, x, z, de, ate)
  local melhor, tempo, indice = math.huge, nil, nil
  for i = de, ate do
    local p, q = pontos[i], pontos[i + 1]
    local dx, dz = q[1] - p[1], q[2] - p[2]
    local l2 = dx * dx + dz * dz
    local u = 0
    if l2 > 0 then u = math.max(0, math.min(1, ((x - p[1]) * dx + (z - p[2]) * dz) / l2)) end
    local ex, ez = p[1] + dx * u - x, p[2] + dz * u - z
    local d2 = ex * ex + ez * ez
    if d2 < melhor then
      melhor, tempo, indice = d2, p[3] + (q[3] - p[3]) * u, i
    end
  end
  return melhor, tempo, indice
end

local function tempoDaReferenciaPerto(pontos, x, z)
  local n = #pontos
  if n < 2 then return nil end
  local d2, tempo, indice = math.huge, nil, nil
  if mini.iCarro then
    d2, tempo, indice = melhorEntre(pontos, x, z, math.max(1, mini.iCarro - 8), math.min(n - 1, mini.iCarro + 25))
  end
  if d2 > 30 * 30 then
    d2, tempo, indice = melhorEntre(pontos, x, z, 1, n - 1)
  end
  mini.iCarro = indice
  if d2 > LONGE_DA_REFERENCIA_M * LONGE_DA_REFERENCIA_M then return nil end
  return tempo
end

local function desenharMarca(q, raio, miolo, borda, espessura)
  ui.drawCircleFilled(q, raio, miolo, 16)
  ui.drawCircle(q, raio, borda, 16, espessura)
end

-- O fantasma e a diferença, para as duas janelas de mapa. Devolve onde o fantasma está
-- (x, z), ou nada antes da primeira passagem pela linha ou sem a volta de referência.
local function oFantasma(carro)
  local ref = mini.referencia
  if not ref or not mini.desdeALinha then return nil end
  local tCarro = (tonumber(carro.lapTimeMs) or 0) / 1000 + (tonumber(ref.tempoNaLinhaDoJogoS) or 0)
  local fx, fz = fantasmaEm(ref.pontos, tCarro)
  -- A diferença ao vivo, calculada aqui: o tempo do carro menos o da referência no mesmo ponto.
  local tRef = tempoDaReferenciaPerto(ref.pontos, carro.position.x, carro.position.z)
  if tRef then
    local d = tCarro - tRef
    if math.abs(d) < DIFERENCA_MAXIMA_S then mini.diferenca = d end
  end
  -- Pedido 45 (C.4): a mesma conta, contra a melhor volta da sessão.
  local melhor = mini.melhor
  mini.difMelhor = nil
  if melhor and #melhor.pontos > 1 then
    local n = #melhor.pontos
    local d2, tempo, indice = math.huge, nil, nil
    if mini.iMelhor then
      d2, tempo, indice = melhorEntre(melhor.pontos, carro.position.x, carro.position.z,
        math.max(1, mini.iMelhor - 8), math.min(n - 1, mini.iMelhor + 25))
    end
    if d2 > 30 * 30 then
      d2, tempo, indice = melhorEntre(melhor.pontos, carro.position.x, carro.position.z, 1, n - 1)
    end
    mini.iMelhor = indice
    if tempo and d2 <= LONGE_DA_REFERENCIA_M * LONGE_DA_REFERENCIA_M and math.abs(tCarro - tempo) < DIFERENCA_MAXIMA_S then
      mini.difMelhor = tCarro - tempo
    end
  end
  return fx, fz
end

local function notaDoFantasma()
  if mini.referencia then
    if mini.desdeALinha then return nil end
    return 'o fantasma aparece depois da próxima passagem pela linha'
  end
  if estado.fora then return 'sem fantasma: backend fora do ar' end
  return 'sem fantasma: ' .. tostring(mini.motivo or 'lendo a volta de referência')
end

-- O texto de cima das duas janelas: a diferença (10 vezes por segundo, para ler sem
-- piscar) ou o aviso, que quebra a linha e cabe na largura da janela.
local function desenharODeCima(t, W, nota, x0, y0)
  x0, y0 = x0 or 0, y0 or 0
  if t - mini.mostradaEm >= 0.1 then
    mini.mostrada = mini.diferenca
    mini.mostradaEm = t
  end
  if nota then
    caixa(nota, 11, vec2(x0 + MARGEM_DO_MINIMAPA, y0 + 4), vec2(W - 8, y0 + TOPO_DO_MINIMAPA + 2), CORES.fraco)
  elseif mini.mostrada then
    local d = mini.mostrada
    local sinal = d >= 0 and '+' or '−'
    ui.dwriteDrawText(sinal .. decimal(math.abs(d), 2) .. ' s', 17, vec2(x0 + MARGEM_DO_MINIMAPA, y0 + 4),
      d > 0 and CORES.perda or CORES.ganho)
    local ref = mini.referencia
    local contra = ref and ref.tipo == 'minha_melhor' and 'para o seu recorde' or 'para a referência'
    ui.dwriteDrawText(contra, 11, vec2(x0 + MARGEM_DO_MINIMAPA + 82, y0 + 10), CORES.apoio)
    -- Pedido 45 (C.4): a diferença para a sua melhor volta da sessão, quando ela existe.
    local dm = mini.difMelhor
    if dm then
      ui.dwriteDrawText((dm >= 0 and '+' or '−') .. decimal(math.abs(dm), 2) .. ' s para a melhor da sessão', 11,
        vec2(x0 + MARGEM_DO_MINIMAPA, y0 + 25), dm > 0 and CORES.perda or CORES.ganho)
    end
  end
end

-- Pedido 36, Parte D.2: a freada da referência na próxima curva, pela posição do carro na volta de
-- referência (o índice do ponto mais perto e o passo da grade).
local function proximaFreada(carro)
  local ref = mini.referencia
  if not ref or type(ref.freadas) ~= 'table' or #ref.freadas == 0 then return nil end
  tempoDaReferenciaPerto(ref.pontos, carro.position.x, carro.position.z)
  local L = tonumber(mini.comprimento) or 0
  if not mini.iCarro or L <= 0 then return nil end
  local s = (mini.iCarro - 1) * L / #ref.pontos
  local melhor, menor = nil, math.huge
  for _, f in ipairs(ref.freadas) do
    local d = ((tonumber(f.s) or 0) - s) % L
    if d < menor then melhor, menor = f, d end
  end
  return melhor
end

local desenharMinimapa

-- Chamada a cada quadro pela janela do minimapa (manifest.ini, FUNCTION_MAIN).
function minimapa(dt)
  local tamanho = ui.windowSize()
  naJanelaInteira(tamanho.x, tamanho.y, desenharMinimapa, dt)
end

desenharMinimapa = function(dt)
  local t = relogio()
  mini.ultimoQuadro = t
  local tamanho = ui.windowSize()
  if CALADO or not MINIMAPA then
    local falta = CALADO and FALTA or FALTA_NO_MINIMAPA
    desenharAviso('Minimapa: esta versão do CSP não tem ' .. table.concat(falta, ', ') .. '.', tamanho)
    return
  end
  if not mini.pista then
    desenharAviso('Minimapa: sem a pista (nem do backend, nem a pista.json da pasta do app).', tamanho)
    return
  end
  local W, H = math.floor(tamanho.x), math.floor(tamanho.y)
  registrarAsMedidas('minimapa', W, H)
  local agoraTamanho = W .. 'x' .. H .. '|' .. table.concat({ areaVisivel(W, H) }, ',')
  if mini.tamanho ~= agoraTamanho then
    mini.mudouEm = mini.mudouEm or t
  else
    mini.mudouEm = nil
  end
  -- A pista é redesenhada só quando o minimapa muda ou a janela para de mudar de tamanho.
  if not mini.canvas or mini.desenhado ~= tostring(mini.versao) .. '|' .. tostring(mini.origem)
      or (mini.mudouEm and t - mini.mudouEm > 0.3) then
    desenharAPista(W, H)
    mini.mudouEm = nil
  end
  if mini.canvas then
    ui.drawImage(mini.canvas, vec2(0, 0), vec2(W, H))
  end

  local ok, carro = pcall(ac.getCar, 0)
  if not ok or not carro then return end
  -- A freada da referência só na próxima curva: uma marca curta atravessando a pista, na cor do fantasma.
  local f = proximaFreada(carro)
  if f and f.pontos and f.pontos[1] and f.pontos[2] then
    local a, b = naTela(f.pontos[1][1], f.pontos[1][2]), naTela(f.pontos[2][1], f.pontos[2][2])
    local mx, my, dx, dy = (a.x + b.x) / 2, (a.y + b.y) / 2, b.x - a.x, b.y - a.y
    local n = math.sqrt(dx * dx + dy * dy)
    if n > 0.01 then
      dx, dy = dx / n * 7, dy / n * 7
      ui.drawLine(vec2(mx - dx, my - dy), vec2(mx + dx, my + dy), CORES.fantasma, 3)
    end
  end
  local fx, fz = oFantasma(carro)
  if fx then
    desenharMarca(naTela(fx, fz), 5, CORES.fantasmaMiolo, CORES.fantasma, 2)
  end
  desenharMarca(naTela(carro.position.x, carro.position.z), 5.5, CORES.voce, CORES.vermelho, 2.5)
  local v = mini.visivel or { 0, 0, W, H }
  desenharODeCima(t, v[3], notaDoFantasma(), v[1], v[2])
  if estado.fora and mini.referencia then
    ui.dwriteDrawText('sem backend', 11, vec2(v[3] - 74, v[4] - 18), CORES.fraco)
  end
end

-- ── o mapa aproximado: a vista de perto da tela Volta ───────────────────

local perto = { zoom = ZOOM_INICIAL_M, angulo = nil, ultimoQuadro = -100 }
local rastro = { pontos = {}, voltas = nil }

-- O seu traçado da volta, lido do jogo 20 vezes por segundo: {x, z, pedal}. Começa de novo na linha.
local function gravarORastro()
  local ok, carro = pcall(ac.getCar, 0)
  if not ok or not carro then return end
  local voltas = tonumber(carro.lapCount) or 0
  if rastro.voltas ~= nil and voltas ~= rastro.voltas then
    rastro.pontos = {}
  end
  rastro.voltas = voltas
  local x, z = carro.position.x, carro.position.z
  local n = #rastro.pontos
  local ultimo = rastro.pontos[n]
  if ultimo and (x - ultimo[1]) ^ 2 + (z - ultimo[2]) ^ 2 < RASTRO_PASSO_M * RASTRO_PASSO_M then return end
  local pedal = 0
  if (tonumber(carro.brake) or 0) >= 0.15 then
    pedal = 2
  elseif (tonumber(carro.gas) or 0) >= 0.9 then
    pedal = 1
  end
  if n >= 5000 then table.remove(rastro.pontos, 1) end
  rastro.pontos[#rastro.pontos + 1] = { x, z, pedal }
end

-- Um traçado na tela, em trechos da mesma cor; os pontos fora da janela ficam de fora.
-- `ip` é a posição do pedal em cada ponto ({x, z, t, pedal} na referência, {x, z, pedal} no seu).
local function tracar(pontos, ate, ip, alfa, largura, tela, W, H)
  local aberto, cor = false, 0
  local ax, az = nil, nil
  for i = 1, math.min(ate, #pontos) do
    local p = pontos[i]
    local sx, sy = tela(p[1], p[2])
    local visivel = sx > -40 and sx < W + 40 and sy > -40 and sy < H + 40
    local pedal = p[ip] or 0
    local salto = ax ~= nil and (p[1] - ax) ^ 2 + (p[2] - az) ^ 2 > SALTO_M * SALTO_M
    if aberto and (not visivel or salto or pedal ~= cor) then
      if visivel and not salto then ui.pathLineTo(vec2(sx, sy)) end
      ui.pathStroke(comAlfa(CORES_DO_PEDAL[cor] or CORES_DO_PEDAL[0], alfa), false, largura)
      aberto = false
    end
    if visivel then
      if not aberto then
        ui.pathClear()
        aberto, cor = true, pedal
      end
      ui.pathLineTo(vec2(sx, sy))
    end
    ax, az = p[1], p[2]
  end
  if aberto then
    ui.pathStroke(comAlfa(CORES_DO_PEDAL[cor] or CORES_DO_PEDAL[0], alfa), false, largura)
  end
end

local function rotuloCentrado(texto, tamanhoDaFonte, sx, sy, cor)
  local largura = #texto * tamanhoDaFonte * 0.55
  if ui.measureDWriteText ~= nil then
    local ok, medida = pcall(ui.measureDWriteText, texto, tamanhoDaFonte)
    if ok and medida then largura = medida.x end
  end
  ui.dwriteDrawText(texto, tamanhoDaFonte, vec2(sx - largura / 2, sy - tamanhoDaFonte / 2), cor)
end

local desenharAproximado

-- Chamada a cada quadro pela janela do mapa aproximado (manifest.ini, FUNCTION_MAIN).
function aproximado(dt)
  local tamanho = ui.windowSize()
  naJanelaInteira(tamanho.x, tamanho.y, desenharAproximado, dt)
end

desenharAproximado = function(dt)
  local t = relogio()
  perto.ultimoQuadro = t
  local tamanho = ui.windowSize()
  if CALADO or not APROXIMADO then
    local falta = CALADO and FALTA or (#FALTA_NO_MINIMAPA > 0 and FALTA_NO_MINIMAPA or FALTA_NO_APROXIMADO)
    desenharAviso('Mapa aproximado: esta versão do CSP não tem ' .. table.concat(falta, ', ') .. '.', tamanho)
    return
  end
  local ok, carro = pcall(ac.getCar, 0)
  if not ok or not carro then return end
  local W, H = tamanho.x, tamanho.y
  registrarAsMedidas('mapa aproximado', W, H)
  local vx0, vy0, vx1, vy1 = areaVisivel(W, H)

  -- O zoom pela roda do mouse, com o ponteiro sobre a janela.
  if ui.windowHovered() then
    local roda = tonumber(ui.mouseWheel()) or 0
    if roda ~= 0 then
      perto.zoom = math.max(ZOOM_MINIMO_M, math.min(ZOOM_MAXIMO_M, perto.zoom * (roda > 0 and 1 / 1.15 or 1.15)))
    end
  end
  local fx, fz = oFantasma(carro)

  -- A câmera: o carro fixo na janela e a pista girando, como a tela Volta (base(x, z) = (z, −x)).
  -- A direção é a da volta de referência perto do carro (mais estável que a do carro numa
  -- escorregada) ou, sem ela, a do carro.
  local x, z = carro.position.x, carro.position.z
  local du, dv = nil, nil
  local ref = mini.referencia
  if ref and mini.iCarro then
    local a, b = ref.pontos[mini.iCarro], ref.pontos[math.min(#ref.pontos, mini.iCarro + 4)]
    if a and b then du, dv = b[2] - a[2], -(b[1] - a[1]) end
  end
  if not du or du * du + dv * dv < 1 then
    du, dv = carro.look.z, -carro.look.x
  end
  local alvo = -math.pi / 2 - math.atan2(dv, du)
  if perto.angulo == nil then
    perto.angulo = alvo
  else
    local giro = (alvo - perto.angulo + math.pi) % (2 * math.pi) - math.pi
    perto.angulo = perto.angulo + giro * math.min(1, (tonumber(dt) or 0.016) / GIRO_S)
  end
  local cs, sn = math.cos(perto.angulo), math.sin(perto.angulo)
  local k = math.min(vx1 - vx0, vy1 - vy0) / perto.zoom
  local cx, cy = (vx0 + vx1) * 0.5, vy0 + (vy1 - vy0) * CENTRO_VERTICAL
  local bu0, bv0 = z, -x
  local function tela(px, pz)
    local eu, ev = pz - bu0, -px - bv0
    return cx + k * (eu * cs - ev * sn), cy + k * (eu * sn + ev * cs)
  end

  ui.drawRectFilled(vec2(0, 0), vec2(W, H), CORES.fundoDoMapa, 6)

  -- A pista detalhada: a imagem girada em volta do carro. Cada canto da janela volta para o
  -- mundo e daí para a imagem (coluna = (x − x0)·k; linha = (−z − y0)·k).
  local img = mini.imagem
  local pronta = false
  if img then
    local function uv(sx, sy)
      local ex, ey = (sx - cx) / k, (sy - cy) / k
      local bu, bv = bu0 + ex * cs + ey * sn, bv0 - ex * sn + ey * cs
      local mx, my = -bv, -bu          -- o mundo (x = −bv, z = bu) nas coordenadas do mapa (x, −z)
      return vec2((mx - img.x0) * img.pxPorMetro / img.largura, (my - img.y0) * img.pxPorMetro / img.altura)
    end
    ui.drawImageQuad(img.caminho, vec2(0, 0), vec2(W, 0), vec2(W, H), vec2(0, H), CORES.branco,
      uv(0, 0), uv(W, 0), uv(W, H), uv(0, H))
    local okP, p = pcall(ui.isImageReady, img.caminho)
    pronta = okP and p
  end
  if not pronta and mini.pista then
    -- Sem a imagem (ou enquanto ela carrega): o contorno do asfalto, como no minimapa.
    for _, contorno in ipairs(mini.pista.contornos) do
      ui.pathClear()
      for _, q in ipairs(contorno) do
        local sx, sy = tela(q[1], q[2])
        ui.pathLineTo(vec2(sx, sy))
      end
      ui.pathStroke(CORES.borda, true, 1.5)
    end
  end

  -- Os traçados: o do fantasma até onde ele está, mais apagado; o seu desde a linha.
  if ref and mini.desdeALinha then
    tracar(ref.pontos, mini.iFantasma + 1, 4, 0.6, 3.5, tela, W, H)
  end
  tracar(rastro.pontos, #rastro.pontos, 3, 1.0, 5, tela, W, H)

  -- Pedido 36, Parte D.2: a freada da referência em todas as curvas da janela, uma linha atravessando o
  -- asfalto (um pouco além das bordas) com o rótulo. O seu traçado mostra onde você freou: o
  -- vermelho começa ali.
  if ref and type(ref.freadas) == 'table' then
    local rotuloDaFreada = ref.tipo == 'minha_melhor' and 'frenagem do seu recorde' or 'frenagem da referência'
    for _, f in ipairs(ref.freadas) do
      if f.pontos and f.pontos[1] and f.pontos[2] then
        local ax, ay = tela(f.pontos[1][1], f.pontos[1][2])
        local bx, by = tela(f.pontos[2][1], f.pontos[2][2])
        local mx, my = (ax + bx) / 2, (ay + by) / 2
        if mx > -40 and mx < W + 40 and my > -40 and my < H + 40 then
          local ex, ey = (bx - ax) * 0.15, (by - ay) * 0.15
          ui.drawLine(vec2(ax - ex, ay - ey), vec2(bx + ex, by + ey), CORES.fantasma, 2.5)
          local lx, ly = bx + ex, by + ey
          if ax - ex > lx then lx, ly = ax - ex, ay - ey end
          ui.dwriteDrawText(rotuloDaFreada, 11, vec2(lx + 4, ly - 7), CORES.fantasma)
        end
      end
    end
  end

  -- O nome das curvas que estão na janela.
  for _, c in ipairs(mini.rotulos) do
    local sx, sy = tela(tonumber(c.x) or 0, tonumber(c.z) or 0)
    if sx > 12 and sx < W - 12 and sy > TOPO_DO_MINIMAPA + 8 and sy < H - 8 then
      rotuloCentrado(tostring(c.nome or c.curva), 12, sx, sy, CORES.rotulo)
    end
  end

  -- O fantasma (ou uma seta na borda, se ele estiver fora da janela) e o carro.
  local rotuloDaRef = ref and ref.tipo == 'minha_melhor' and 'Sua melhor' or 'Referência'
  if fx then
    local gx, gy = tela(fx, fz)
    if gx > 14 and gx < W - 14 and gy > 14 and gy < H - 14 then
      desenharMarca(vec2(gx, gy), 8, CORES.fantasmaMiolo, CORES.fantasma, 2.5)
      rotuloCentrado(rotuloDaRef, 12, gx, gy - 16, CORES.texto)
    else
      local mx, my = math.max(18, math.min(W - 18, gx)), math.max(18, math.min(H - 18, gy))
      local a = math.atan2(gy - cy, gx - cx)
      local ca, sa = math.cos(a), math.sin(a)
      local function girado(px, py) return vec2(mx + px * ca - py * sa, my + px * sa + py * ca) end
      ui.drawTriangleFilled(girado(8, 0), girado(-6, -6), girado(-6, 6), CORES.fantasma)
    end
  end
  desenharMarca(vec2(cx, cy), 8.5, CORES.voce, CORES.vermelho, 2.5)
  rotuloCentrado('Você · V' .. tostring((tonumber(carro.lapCount) or 0) + 1), 12, cx, cy + 18, CORES.texto)

  -- O texto de cima numa faixa escura: a pista passa por baixo dele.
  ui.drawRectFilled(vec2(vx0, vy0), vec2(vx1, vy0 + TOPO_DO_MINIMAPA + 2), CORES.faixaDoTexto, 6)
  desenharODeCima(t, vx1, notaDoFantasma(), vx0, vy0)
  if estado.fora and ref then
    ui.dwriteDrawText('sem backend', 11, vec2(vx1 - 74, vy1 - 18), CORES.fraco)
  end
end

-- ── o replay da curva (pedido 36, Parte E) ──────────────────────────────

-- O que o engenheiro mostra quando fala de uma curva: a curva vista de cima, sobre a pista
-- tratada (a `pista_detalhada.png`), com as duas linhas ("você" e "Referência"), os dois
-- carros andando cada um no seu próprio tempo a partir da mesma entrada, as duas freadas com
-- a distância, as duas mínimas com o valor, o traçado e o tempo perdido. Os dados vêm de
-- `/api/radio/replay/<id>`, uma vez por mensagem.
--
-- * Na reta: aparece junto com a fala de uma análise ou de uma frase do coach com causa,
--   toca cada curva citada e some quando a janela de rádio acaba (o `restaS` da mensagem,
--   calculado pelo backend na entrega). Nunca dentro das 14 curvas.
-- * Nos boxes ou com o jogo pausado: a última análise, em repetição e com a janela maior,
--   até você sair.
-- Pedido 43:
-- * na frase do coach, os números da voz (a freada, as mínimas e o tempo, onde o coach mediu)
--   e o trecho da fala, uma faixa clara na pista e nos visuais; sem o traçado (o coach não o mede);
-- * sob a animação, os visuais: a faixa do pedal, a diferença acumulada e a velocidade, pela
--   distância desde a entrada, com o cursor de cada carro. Só quando a rota traz os dados (o
--   backend do 0.5.0 não traz: a janela fica como antes). Quando a janela é pequena, sai primeiro
--   a velocidade, depois a diferença e por último o pedal; o replay fica com pelo menos 150 px;
-- * nos boxes ou com o jogo pausado, a grade da sessão (as últimas 8 voltas válidas), embaixo.
local REPLAY_PAUSA_NO_FIM_S = 1.2       -- o fim de cada curva fica parado um pouco
local REPLAY_MINIMO_S = 6               -- na reta, sem o `restaS` da mensagem (um backend antigo)
local REPLAY_AUMENTO_NOS_BOXES = 2.0    -- nos boxes, a janela cresce isto (pedido 45: 2 vezes, para caber a lista)
local REPLAY_TOPO = 24
local REPLAY_TOPO_COM_A_VOZ = 42         -- com os números da voz na segunda linha
-- Pedido 45 (Parte D): a câmera de perto, a mesma da tela Ao vivo (frontend/src/aoVivo/replay.ts).
local REPLAY_ZOOM_M = 80                 -- no lado menor da área: um carro de 4,5 m fica com ~15 px em 300 px
local REPLAY_ENQUADRAR_S = 1.0           -- a curva inteira, para se localizar
local REPLAY_APROXIMAR_S = 0.8           -- e a aproximação
local REPLAY_LENTIDAO = 0.5              -- o trecho da causa, na metade da velocidade
local REPLAY_MARGEM = 18
-- Pedido 43: as alturas dos visuais e o mínimo do replay (frontend/src/aoVivo/replay.ts, dividirAArea).
local ALTURA_DO_PEDAL, ALTURA_DA_DIFERENCA, ALTURA_DA_VELOCIDADE = 30, 60, 74
local REPLAY_MINIMO = 150
local COLUNA_DOS_NOMES = 34
-- (numa tabela, como as do engenheiro: o limite de 200 variáveis locais do Lua; pedido 52, 22/11)
local GRADEC = {
  VOLTAS = 8,                  -- nos boxes, as últimas 8 voltas válidas
  LEITURA_S = 5,
  PERDA_FORTE_S = 1.0,
}
local COR_DO_TRECHO = rgbm(1, 1, 1, 0.16)            -- o trecho da fala nos visuais
local COR_DO_TRECHO_NA_PISTA = rgbm(1, 1, 1, 0.32)   -- e sobre a pista, mais forte

local rp = {
  dados = {},            -- [id da mensagem] = { curvas }
  ordem = {},            -- os ids guardados, do mais antigo ao mais novo (no máximo 6)
  atual = nil, inicio = 0, ateQuando = 0,
  ultimaAnalise = nil,
  noBox = false, inicioNoBox = 0,
  janela = nil, tamanhoOriginal = nil, avisouTamanho = false,
  ultimoQuadro = -100,
  grade = nil, gradeLidaEm = -100, gradeSemRota = false,   -- pedido 43: a grade da sessão
  zoom = REPLAY_ZOOM_M, vigiado = nil, estavaVisivel = nil,  -- pedido 45
}

-- Pedido 45 (Parte E): as voltas da sessão, nos boxes.
local bx = {
  lista = nil, lidaEm = -100, semRota = false,
  rolagem = 0, dados = nil, inicio = 0, volta = nil, curva = nil, carregando = false,
  aviso = nil, avisoAte = 0, motivo = nil,
}

local function guardarReplay(id, curvas)
  rp.dados[id] = curvas
  rp.ordem[#rp.ordem + 1] = id
  while #rp.ordem > 6 do
    local velho = table.remove(rp.ordem, 1)
    if velho ~= rp.ultimaAnalise then rp.dados[velho] = nil end
  end
end

-- Chamada quando uma mensagem com replay vira o cartão atual (`avancar`).
comecarReplay = function(m, t)
  if type(m.replay) ~= 'table' or type(m.replay.url) ~= 'string' then return end
  local id = m.id
  rp.atual, rp.inicio = id, t
  rp.ateQuando = t + (tonumber(m.restaS) or REPLAY_MINIMO_S)
  if m.origem == 'analise' then rp.ultimaAnalise = id end
  if rp.dados[id] then return end
  pedirAoBackend(BACKEND .. m.replay.url, function(err, r)
    if err or not r or r.status ~= 200 then
      log('replay: o backend não entregou o replay da mensagem ' .. tostring(id) .. ' (' .. tostring(err or (r and r.status)) .. ')')
      return
    end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and type(dados.curvas) == 'table' and #dados.curvas > 0 then
      guardarReplay(id, dados.curvas)
    end
  end)
end

-- A câmera da curva, a mesma da tela Ao vivo (frontend/src/aoVivo/replay.ts): a entrada para
-- cima, na orientação do mapa do app (base(x, z) = (z, −x)), fixa durante a curva.
-- Pedido 45 (Parte D): ela acompanha os carros. O centro fica entre "você" e a referência, com
-- `zoomM` no lado menor da área; se os dois se afastam mais que a janela, ela se afasta o necessário,
-- no máximo até a curva inteira, onde os dois sempre cabem. `real` é o tempo desde o começo do
-- replay: a curva inteira por REPLAY_ENQUADRAR_S, e depois a aproximação.
local posicaoNoTempo

local function cameraDaCurva(c, t, real, zoomM, x0, y0, W, H, topo)
  local ref = c.linhas.referencia
  local a, b = ref[1], ref[math.min(#ref, 11)]
  local du, dv = b[2] - a[2], -(b[1] - a[1])
  local ang = -math.pi / 2 - math.atan2(dv, du)
  local cs, sn = math.cos(ang), math.sin(ang)
  local function girar(x, z)
    local u, v = z, -x
    return u * cs - v * sn, u * sn + v * cs
  end
  -- A caixa das duas linhas muda só com a curva: na volta inteira são milhares de pontos por quadro.
  local caixa = c.caixaDaCamera
  if not caixa then
    local gx0, gx1, gy0, gy1 = math.huge, -math.huge, math.huge, -math.huge
    for _, linha in ipairs({ c.linhas.voce, ref }) do
      for _, p in ipairs(linha) do
        local gx, gy = girar(p[1], p[2])
        gx0, gx1 = math.min(gx0, gx), math.max(gx1, gx)
        gy0, gy1 = math.min(gy0, gy), math.max(gy1, gy)
      end
    end
    caixa = { gx0, gx1, gy0, gy1 }
    c.caixaDaCamera = caixa
  end
  local uteisX, uteisY = math.max(W - 2 * REPLAY_MARGEM, 1), math.max(H - 2 * REPLAY_MARGEM - topo, 1)
  local kCheia = math.min(uteisX / math.max(caixa[2] - caixa[1], 1), uteisY / math.max(caixa[4] - caixa[3], 1))
  local ax, ay = x0 + W / 2, y0 + topo + (H - topo) / 2
  local rcx, rcy = (caixa[1] + caixa[2]) / 2, (caixa[3] + caixa[4]) / 2
  local vx, vz = posicaoNoTempo(c.linhas.voce, t)
  local rx, rz = posicaoNoTempo(ref, t)
  local gvx, gvy = girar(vx, vz)
  local grx, gry = girar(rx, rz)
  local kPerto = math.min(uteisX, uteisY) / math.max(zoomM, 1)
  local kDosDois = math.min(uteisX / math.max(math.abs(gvx - grx), 0.001), uteisY / math.max(math.abs(gvy - gry), 0.001))
  local kAlvo = math.min(kPerto, kDosDois)
  local f = math.max(0, math.min(1, (real - REPLAY_ENQUADRAR_S) / REPLAY_APROXIMAR_S))
  local suave = f * f * (3 - 2 * f)
  local k = kCheia * (kAlvo / kCheia) ^ suave
  rcx = rcx + ((gvx + grx) / 2 - rcx) * suave
  rcy = rcy + ((gvy + gry) / 2 - rcy) * suave
  local cam = { k = k, ax = ax, ay = ay, rcx = rcx, rcy = rcy, cs = cs, sn = sn }
  function cam.tela(x, z)
    local gx, gy = girar(x, z)
    return ax + k * (gx - rcx), ay + k * (gy - rcy)
  end
  -- O inverso, para a imagem da pista: da tela ao mundo e dele às coordenadas do mapa (x, −z).
  function cam.mapa(sx, sy)
    local gx, gy = (sx - ax) / k + rcx, (sy - ay) / k + rcy
    local u, v = gx * cs + gy * sn, -gx * sn + gy * cs
    local x, z = -v, u
    return x, -z
  end
  return cam
end

-- O trecho marcado na pista e nos visuais: o da fala (pedido 43) ou o da causa (pedido 45).
local function trechoMarcado(c)
  if type(c.voz) == 'table' then return tonumber(c.voz.inicioM) or 0, tonumber(c.voz.fimM) or 0, 'trecho da fala' end
  if type(c.causa) == 'table' then return tonumber(c.causa.inicioM) or 0, tonumber(c.causa.fimM) or 0, 'trecho da causa' end
  return nil
end

-- Pedido 45 (D.4): do tempo real ao tempo do replay (`planoDoTempo` da tela Ao vivo). Primeiro
-- REPLAY_ENQUADRAR_S parado na entrada; o trecho em câmera lenta quando o tempo deixar. `disponivel`: o que
-- resta da janela de rádio, na reta. Se a curva não couber, o replay começa um pouco antes do trecho.
local function planoDoTempo(c, disponivel)
  local linha = c.linhas.voce
  local passo = tonumber(c.passoM) or 0
  local ia, ib = trechoMarcado(c)
  local ta, tb = 0, 0
  if ia and passo > 0 then
    local function noTempo(d) return linha[math.min(#linha, math.max(1, math.floor(d / passo + 0.5) + 1))][3] end
    ta, tb = noTempo(ia), noTempo(ib)
  end
  local duracao = tonumber(c.duracaoS) or 0
  local t0 = 0
  if disponivel and REPLAY_ENQUADRAR_S + duracao > disponivel and tb > ta then
    t0 = math.max(0, math.min(ta - 1.5, duracao - (disponivel - REPLAY_ENQUADRAR_S)))
  end
  local extra = tb > ta and (tb - ta) * (1 / REPLAY_LENTIDAO - 1) or 0
  local semLento = REPLAY_ENQUADRAR_S + duracao - t0
  local lento = extra > 0 and (not disponivel or semLento + extra <= disponivel)
  return { t0 = t0, lentoDe = ta, lentoAte = tb, lento = lento, totalReal = semLento + (lento and extra or 0) }
end

local function tempoNoReplay(p, real)
  local r = real - REPLAY_ENQUADRAR_S
  if r <= 0 then return p.t0 end
  local t = p.t0 + r
  if not p.lento or t <= p.lentoDe then return t end
  local noLento = (t - p.lentoDe) * REPLAY_LENTIDAO
  local dur = p.lentoAte - p.lentoDe
  if noLento <= dur then return p.lentoDe + noLento end
  return p.lentoAte + (t - p.lentoDe - dur / REPLAY_LENTIDAO)
end

-- Onde o carro está no tempo `t` (cada um no seu tempo; o fim da linha depois dela).
posicaoNoTempo = function(linha, t)
  local n = #linha
  if n == 0 then return 0, 0 end
  if t <= linha[1][3] then return linha[1][1], linha[1][2] end
  if t >= linha[n][3] then return linha[n][1], linha[n][2] end
  local a, b = 1, n
  while b - a > 1 do
    local m = math.floor((a + b) / 2)
    if linha[m][3] <= t then a = m else b = m end
  end
  local p, q = linha[a], linha[b]
  local u = q[3] > p[3] and (t - p[3]) / (q[3] - p[3]) or 0
  return p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u
end

local function larguraDoRotulo(texto)
  local largura = #texto * 6
  if ui.measureDWriteText ~= nil then
    local ok, medida = pcall(ui.measureDWriteText, texto, 11)
    if ok and medida then largura = medida.x end
  end
  return largura + 6
end

-- Os rótulos do replay não cobrem um ao outro, nem os carros e as marcas, nem saem da janela:
-- cada um tenta, em ordem, os lugares em volta do seu ponto (o preferido primeiro), encostado e
-- depois cada vez mais longe (com um fio até o ponto); se nenhum estiver livre, fica no
-- preferido, empurrado para dentro da janela.
local LUGARES_DO_ROTULO = { 'direita', 'esquerda', 'abaixo', 'acima', 'direitaAcima', 'esquerdaAbaixo',
                            'direitaAbaixo', 'esquerdaAcima' }
local ALTURA_DO_ROTULO = 15
local AFASTAMENTOS_DO_ROTULO = { 0, 14, 28, 44, 60 }
local DIRECAO_DO_ROTULO = { direita = { 1, 0 }, esquerda = { -1, 0 }, abaixo = { 0, 1 }, acima = { 0, -1 },
                            direitaAcima = { 0.7, -0.7 }, esquerdaAbaixo = { -0.7, 0.7 },
                            direitaAbaixo = { 0.7, 0.7 }, esquerdaAcima = { -0.7, -0.7 } }

local function novoQuadroDeRotulos(x0, y0, W, H, topo)
  return { area = { x0 + 2, y0 + topo + 2, x0 + W - 2, y0 + H - 2 }, ocupados = {} }
end

local function ocupar(q, x, y, raio)
  q.ocupados[#q.ocupados + 1] = { x - raio, y - raio, x + raio, y + raio }
end

local function cantoDoRotulo(lugar, x, y, w, h)
  if lugar == 'direita' then return x + 8, y - h / 2 end
  if lugar == 'esquerda' then return x - 8 - w, y - h / 2 end
  if lugar == 'abaixo' then return x - w / 2, y + 8 end
  if lugar == 'acima' then return x - w / 2, y - 8 - h end
  if lugar == 'direitaAcima' then return x + 6, y - 6 - h end
  if lugar == 'esquerdaAbaixo' then return x - 6 - w, y + 6 end
  if lugar == 'direitaAbaixo' then return x + 6, y + 6 end
  return x - 6 - w, y - 6 - h
end

local function rotulo(q, texto, x, y, cor, preferido)
  local a = q.area
  -- Pedido 45 (D.6): a marca fora da tela não ganha rótulo: os números da voz estão no alto.
  if x < a[1] or x > a[3] or y < a[2] or y > a[4] then return end
  local w, h = larguraDoRotulo(texto), ALTURA_DO_ROTULO
  local function livre(bx, by)
    if bx < a[1] or by < a[2] or bx + w > a[3] or by + h > a[4] then return false end
    for _, r in ipairs(q.ocupados) do
      if bx < r[3] and r[1] < bx + w and by < r[4] and r[2] < by + h then return false end
    end
    return true
  end
  local bx, by, longe
  for _, d in ipairs(AFASTAMENTOS_DO_ROTULO) do
    for i = 0, #LUGARES_DO_ROTULO do
      local lugar = i == 0 and preferido or LUGARES_DO_ROTULO[i]
      local dir = DIRECAO_DO_ROTULO[lugar]
      local cx, cy = cantoDoRotulo(lugar, x + dir[1] * d, y + dir[2] * d, w, h)
      if livre(cx, cy) then bx, by, longe = cx, cy, d > 0 break end
    end
    if bx then break end
  end
  if not bx then
    bx, by = cantoDoRotulo(preferido, x, y, w, h)
    bx = math.min(math.max(bx, a[1]), a[3] - w)
    by = math.min(math.max(by, a[2]), a[4] - h)
  end
  q.ocupados[#q.ocupados + 1] = { bx, by, bx + w, by + h }
  if longe then
    ui.drawLine(vec2(x, y), vec2(math.min(math.max(x, bx), bx + w), math.min(math.max(y, by), by + h)), cor, 1)
  end
  ui.drawRectFilled(vec2(bx, by), vec2(bx + w, by + h), CORES.fantasmaMiolo, 3)
  ui.dwriteDrawText(texto, 11, vec2(bx + 3, by + 1), cor)
end

-- Pedido 43: os índices da linha dentro do trecho da fala, ou nada.
local function indicesDoTrecho(c)
  local inicioM, fimM = trechoMarcado(c)
  if not inicioM or not tonumber(c.passoM) then return nil end
  local n = #c.linhas.referencia
  local a = math.max(1, math.floor(inicioM / c.passoM + 0.5) + 1)
  local b = math.min(n, math.floor(fimM / c.passoM + 0.5) + 1)
  if b > a then return a, b end
  return nil
end

-- O alto: "C12, esquerda · volta 2 · perde 0,64 s no trecho da fala" (o tempo da voz), ou a perda na curva.
local function tempoDeVolta(s)
  local m = math.floor(s / 60)
  local resto = s - 60 * m
  return m .. ':' .. (resto < 10 and '0' or '') .. decimal(resto, 3)
end

local function textoDoAlto(c)
  local aviso = type(c.aviso) == 'string' and (' · ' .. c.aviso) or ''
  if c.voltaInteira then
    local p = tonumber(c.perdaS) or 0
    local tempo = tonumber(c.tempoDaVoltaS) and (' · ' .. tempoDeVolta(tonumber(c.tempoDaVoltaS))) or ''
    return 'volta ' .. tostring(c.volta) .. tempo .. ' · ' .. (p >= 0 and '+' or '−') .. decimal(math.abs(p), 3) .. ' s' .. aviso
  end
  local volta = c.volta and (' · volta ' .. tostring(c.volta)) or ''
  local inicio = tostring(c.curva) .. ', ' .. tostring(c.lado) .. volta .. aviso
  if type(c.voz) == 'table' then
    local p = tonumber(c.voz.perdaS)
    if not p then return inicio end
    return inicio .. ' · ' .. (p >= 0 and 'perde ' or 'ganha ') .. decimal(math.abs(p), 2) .. ' s no trecho da fala'
  end
  local perda = tonumber(c.perdaS) or 0
  return inicio .. ' · ' .. (perda >= 0 and 'perde ' or 'ganha ') .. decimal(math.abs(perda), 2) .. ' s nesta curva'
end

local function desenharACurva(c, t, real, x0, y0, W, H)
  local topo = type(c.textoDaVoz) == 'string' and REPLAY_TOPO_COM_A_VOZ or REPLAY_TOPO
  local cam = cameraDaCurva(c, t, real, rp.zoom, x0, y0, W, H, topo)
  ui.drawRectFilled(vec2(x0, y0), vec2(x0 + W, y0 + H), CORES.fundoDoMapa, 6)
  local img = mini.imagem
  if img then
    local function uv(sx, sy)
      local mx, my = cam.mapa(sx, sy)
      return vec2((mx - img.x0) * img.pxPorMetro / img.largura, (my - img.y0) * img.pxPorMetro / img.altura)
    end
    ui.drawImageQuad(img.caminho, vec2(x0, y0), vec2(x0 + W, y0), vec2(x0 + W, y0 + H), vec2(x0, y0 + H), CORES.branco,
      uv(x0, y0), uv(x0 + W, y0), uv(x0 + W, y0 + H), uv(x0, y0 + H))
  end
  local function linha(pontos, cor)
    ui.pathClear()
    for _, p in ipairs(pontos) do
      local sx, sy = cam.tela(p[1], p[2])
      ui.pathLineTo(vec2(sx, sy))
    end
    ui.pathStroke(cor, false, 2.5)
  end
  -- Pedido 43: o trecho da fala, uma faixa clara sobre a pista (o microssetor que a voz mediu).
  local ta, tb = indicesDoTrecho(c)
  if ta then
    ui.pathClear()
    for i = ta, tb do
      local p = c.linhas.referencia[i]
      local sx, sy = cam.tela(p[1], p[2])
      ui.pathLineTo(vec2(sx, sy))
    end
    ui.pathStroke(COR_DO_TRECHO_NA_PISTA, false, 16)
  end
  linha(c.linhas.referencia, CORES.fantasma)
  linha(c.linhas.voce, CORES.vermelho)
  -- Os pontos que os rótulos não cobrem: os dois carros, as freadas, as mínimas e o traçado.
  local q = novoQuadroDeRotulos(x0, y0, W, H, topo)
  local rx, rz = posicaoNoTempo(c.linhas.referencia, t)
  local vx, vz = posicaoNoTempo(c.linhas.voce, t)
  local rsx, rsy = cam.tela(rx, rz)
  local vsx, vsy = cam.tela(vx, vz)
  ocupar(q, rsx, rsy, 9)
  ocupar(q, vsx, vsy, 9)
  -- Pedido 43: na frase do coach, a rota pode vir sem as mínimas e sem o traçado.
  local mv = type(c.minimas) == 'table' and c.minimas.voce or nil
  local mr = type(c.minimas) == 'table' and c.minimas.referencia or nil
  local mvx, mvy, mrx, mry
  if mv and mr then
    mvx, mvy = cam.tela(mv.x, mv.z)
    mrx, mry = cam.tela(mr.x, mr.z)
    ocupar(q, mvx, mvy, 5)
    ocupar(q, mrx, mry, 5)
  end
  local tem_tracado = type(c.tracado) == 'table'
  local tvx, tvy, trx, try
  if tem_tracado then
    local tv, tr = c.tracado.voce, c.tracado.referencia
    tvx, tvy = cam.tela(tv[1], tv[2])
    trx, try = cam.tela(tr[1], tr[2])
    ocupar(q, tvx, tvy, 5)
    ocupar(q, trx, try, 5)
  end
  if ta then
    local meio = c.linhas.referencia[math.floor((ta + tb) / 2)]
    local sx, sy = cam.tela(meio[1], meio[2])
    local _, _, nomeDoTrecho = trechoMarcado(c)
    rotulo(q, nomeDoTrecho or 'trecho', sx, sy, CORES.texto, 'esquerda')
  end
  -- As freadas: um traço em cada linha e a distância entre elas.
  local contra = c.referencia == 'minha_melhor' and 'do seu recorde' or 'da referência'
  local function traco(m, cor)
    if type(m) ~= 'table' then return nil end
    local sx, sy = cam.tela(tonumber(m.x) or 0, tonumber(m.z) or 0)
    ui.drawLine(vec2(sx - 7, sy), vec2(sx + 7, sy), cor, 3)
    ocupar(q, sx, sy, 7)
    return sx, sy
  end
  local freadas = type(c.freadas) == 'table' and c.freadas or {}
  local fx, fy = traco(freadas.voce, CORES.vermelho)
  traco(freadas.referencia, CORES.fantasma)
  local d = tonumber(freadas.distanciaM)
  if fx and d then
    local m = math.floor(math.abs(d) + 0.5)
    local texto = m < 1 and ('você freia no mesmo ponto ' .. contra:gsub('^da ', 'que a '))
      or ('você freia ' .. m .. ' m ' .. (d < 0 and 'antes ' or 'depois ') .. contra)
    rotulo(q, texto, fx, fy, CORES.vermelho, 'direita')
  end
  -- O traçado: uma seta entre as duas linhas, no ponto da mínima da referência (só na análise).
  local amarelo = CORES_DO_PEDAL[0]
  if tem_tracado then
    if math.sqrt((tvx - trx) ^ 2 + (tvy - try) ^ 2) > 2 then
      ui.drawLine(vec2(trx, try), vec2(tvx, tvy), amarelo, 1.5)
      local a = math.atan2(tvy - try, tvx - trx)
      ui.drawTriangleFilled(vec2(tvx, tvy), vec2(tvx - 7 * math.cos(a - 0.5), tvy - 7 * math.sin(a - 0.5)),
        vec2(tvx - 7 * math.cos(a + 0.5), tvy - 7 * math.sin(a + 0.5)), amarelo)
    end
    rotulo(q, 'você passa ' .. decimal(tonumber(c.tracado.distanciaM) or 0, 1) .. ' m mais à ' .. tostring(c.tracado.lado),
      (tvx + trx) / 2, (tvy + try) / 2, amarelo, 'abaixo')
  end
  -- As mínimas, no ponto de cada uma.
  if mv and mr then
    ui.drawCircleFilled(vec2(mvx, mvy), 3.5, CORES.vermelho, 12)
    ui.drawCircleFilled(vec2(mrx, mry), 3.5, CORES.fantasma, 12)
    rotulo(q, 'mínima ' .. math.floor(mv.kmh + 0.5) .. ' km/h', mvx, mvy, CORES.vermelho, 'esquerda')
    rotulo(q, 'mínima ' .. math.floor(mr.kmh + 0.5) .. ' km/h', mrx, mry, CORES.fantasma, 'direita')
  end
  -- Os dois carros, cada um no seu tempo.
  desenharMarca(vec2(rsx, rsy), 6.5, CORES.fantasmaMiolo, CORES.fantasma, 2.5)
  desenharMarca(vec2(vsx, vsy), 6.5, CORES.voce, CORES.vermelho, 2.5)
  rotulo(q, tostring(c.rotuloDaReferencia or 'Referência'), rsx, rsy, CORES.fantasma, 'direitaAcima')
  rotulo(q, 'você', vsx, vsy, CORES.texto, 'esquerdaAbaixo')
  -- O alto: a curva, a volta e o tempo perdido (na frase do coach, o da voz).
  ui.drawRectFilled(vec2(x0, y0), vec2(x0 + W, y0 + topo), CORES.faixaDoTexto, 6)
  ui.dwriteDrawText(textoDoAlto(c), 12, vec2(x0 + 10, y0 + 5), CORES.texto)
  -- Pedido 45 (D.6): os números da voz, mesmo quando a marca está fora da tela.
  if type(c.textoDaVoz) == 'string' then
    ui.dwriteDrawText(corte(c.textoDaVoz, 90), 11, vec2(x0 + 10, y0 + 23), CORES.perda)
  end
end

-- ── os visuais (pedido 43, Parte C) ────────────────────────────────────
-- As mesmas contas da tela Ao vivo (frontend/src/aoVivo/replay.ts e ReplayDaCurva.tsx).

local function temVisuais(c)
  local v = c.velocidades
  return tonumber(c.passoM) ~= nil and type(v) == 'table' and type(v.voce) == 'table' and type(v.referencia) == 'table'
    and #v.voce == #c.linhas.voce and #v.referencia == #c.linhas.referencia
end

-- Onde o carro está no tempo `t`, em metros desde a entrada (o cursor dos visuais).
local function distanciaNoTempo(linha, t, passo)
  local n = #linha
  if n == 0 or t <= linha[1][3] then return 0 end
  if t >= linha[n][3] then return (n - 1) * passo end
  local a, b = 1, n
  while b - a > 1 do
    local m = math.floor((a + b) / 2)
    if linha[m][3] <= t then a = m else b = m end
  end
  local u = linha[b][3] > linha[a][3] and (t - linha[a][3]) / (linha[b][3] - linha[a][3]) or 0
  return (a - 1 + u) * passo
end

-- A divisão da área: o replay fica com pelo menos REPLAY_MINIMO; na ordem de importância, entram
-- o pedal, a diferença e a velocidade, enquanto couberem. De cima para baixo: o replay, o pedal,
-- a diferença e a velocidade.
local function dividirAJanela(x0, y0, W, H, comVisuais)
  local d = { replay = { x0, y0, W, H } }
  if not comVisuais then return d end
  local resto = H
  local alturas = { pedal = ALTURA_DO_PEDAL, diferenca = ALTURA_DA_DIFERENCA, velocidade = ALTURA_DA_VELOCIDADE }
  local entram = {}
  for _, nome in ipairs({ 'pedal', 'diferenca', 'velocidade' }) do
    if resto - alturas[nome] < REPLAY_MINIMO then break end
    resto = resto - alturas[nome]
    entram[nome] = true
  end
  d.replay = { x0, y0, W, resto }
  local y = y0 + resto
  for _, nome in ipairs({ 'pedal', 'diferenca', 'velocidade' }) do
    if entram[nome] then
      d[nome] = { x0, y, W, alturas[nome] }
      y = y + alturas[nome]
    end
  end
  return d
end

-- O fundo de um visual, a faixa do trecho da fala, o título; devolve a escala de x (metros -> tela).
local function moldura(c, a, titulo, totalM)
  local x, y, w, h = a[1], a[2], a[3], a[4]
  ui.drawRectFilled(vec2(x, y), vec2(x + w, y + h - 2), CORES.fundoDoMapa, 0)
  local x0 = x + COLUNA_DOS_NOMES
  local largura = w - COLUNA_DOS_NOMES - 8
  local total = totalM or math.max((#c.linhas.voce - 1) * c.passoM, 1)
  local function emX(dm) return x0 + largura * dm / total end
  local inicioM, fimM = trechoMarcado(c)
  if inicioM then
    ui.drawRectFilled(vec2(emX(inicioM), y), vec2(emX(fimM), y + h - 2), COR_DO_TRECHO, 0)
  end
  if titulo ~= '' then ui.dwriteDrawText(titulo, 10, vec2(x0 + 2, y + 2), CORES.fraco) end
  return emX
end

local function cursores(c, t, a, emX, deslocamento, totalM)
  for _, par in ipairs({ { c.linhas.referencia, CORES.fantasma }, { c.linhas.voce, CORES.vermelho } }) do
    local dm = distanciaNoTempo(par[1], t, c.passoM) + (deslocamento or 0)
    -- na análise, o carro pode estar fora do trecho da curva
    if dm >= 0 and dm <= (totalM or math.huge) then
      local xx = emX(dm)
      ui.drawLine(vec2(xx, a[2]), vec2(xx, a[2] + a[4] - 2), par[2], 1.5)
    end
  end
end

-- C.3: as duas faixas do pedal, pelas cores do traçado pintado pelo pedal (o mapa aproximado).
local function desenharOPedal(c, t, a)
  local emX = moldura(c, a, '')
  local function faixa(linha, y, nome, cor)
    local n = #linha
    local i = 1
    while i <= n do
      local pedal = linha[i][4] or 0
      local j = i
      while j < n and (linha[j + 1][4] or 0) == pedal do j = j + 1 end
      local de = math.max(0, (i - 1.5) * c.passoM)
      local ate = math.min((n - 1) * c.passoM, (j - 0.5) * c.passoM)
      ui.drawRectFilled(vec2(emX(de), y), vec2(math.max(emX(ate), emX(de) + 1), y + 10), CORES_DO_PEDAL[pedal] or CORES_DO_PEDAL[0], 0)
      i = j + 1
    end
    ui.dwriteDrawText(nome, 10, vec2(a[1] + 4, y - 1), cor)
  end
  faixa(c.linhas.voce, a[2] + 3, 'você', CORES.vermelho)
  faixa(c.linhas.referencia, a[2] + 15, c.referencia == 'minha_melhor' and 'sua' or 'ref.', CORES.fantasma)
  cursores(c, t, a, emX)
end

-- C.2: a diferença acumulada (o seu tempo menos o da referência), com as separações na freada, na
-- mínima e na saída. Na análise, cobre o trecho inteiro da curva e termina na perda da curva (o eixo
-- não é o da animação); na frase do coach, vai da entrada à saída do replay.
local function desenharADiferenca(c, t, a)
  local trecho = type(c.diferencaNoTrecho) == 'table' and c.diferencaNoTrecho or nil
  local dif, maior, passo, totalM, deslocamento = {}, 0.05, c.passoM, nil, 0
  local titulo = 'diferença acumulada (s): sobe quando você perde'
  if trecho and type(trecho.valores) == 'table' and #trecho.valores > 1 then
    dif, passo = trecho.valores, tonumber(trecho.passoM) or c.passoM
    totalM, deslocamento = tonumber(trecho.comprimentoM), tonumber(trecho.entradaDoReplayM) or 0
    titulo = 'diferença acumulada no trecho da curva (s): sobe quando você perde'
  else
    local v, r = c.linhas.voce, c.linhas.referencia
    for i = 1, #v do dif[i] = v[i][3] - (r[i] or r[#r])[3] end
  end
  local emX = moldura(c, a, titulo, totalM)
  local n = #dif
  for i = 1, n do maior = math.max(maior, math.abs(dif[i])) end
  local topo = a[2] + 16
  local meio = topo + (a[4] - 20) / 2
  local function emY(x) return meio - ((a[4] - 22) / 2) * (x / maior) end
  ui.drawLine(vec2(emX(0), meio), vec2(emX((n - 1) * passo), meio), CORES.borda, 1)
  local perda, ganho = comAlfa(CORES.perda, 0.35), comAlfa(CORES.ganho, 0.35)
  for i = 1, n - 1 do
    local xa, xb = emX((i - 1) * passo), emX(i * passo)
    local ya, yb = emY(dif[i]), emY(dif[i + 1])
    if dif[i] >= 0 and dif[i + 1] >= 0 then
      ui.drawQuadFilled(vec2(xa, meio), vec2(xa, ya), vec2(xb, yb), vec2(xb, meio), perda)
    elseif dif[i] <= 0 and dif[i + 1] <= 0 then
      ui.drawQuadFilled(vec2(xa, meio), vec2(xb, meio), vec2(xb, yb), vec2(xa, ya), ganho)
    end
  end
  ui.pathClear()
  for i = 1, n do ui.pathLineTo(vec2(emX((i - 1) * passo), emY(dif[i]))) end
  ui.pathStroke(CORES.vermelho, false, 1.5)
  local s = type(c.secoes) == 'table' and c.secoes or {}
  for _, par in ipairs({ { s.freadaM, 'frenagem' }, { s.minimaM, 'mínima' }, { s.saidaM, 'saída' } }) do
    local dm = tonumber(par[1])
    if dm then dm = dm + deslocamento end
    if dm and dm >= 0 and dm <= (totalM or math.huge) then
      local xx = emX(dm)
      for yy = topo, a[2] + a[4] - 4, 6 do
        ui.drawLine(vec2(xx, yy), vec2(xx, math.min(yy + 3, a[2] + a[4] - 2)), CORES.contorno, 1)
      end
      ui.dwriteDrawText(par[2], 10, vec2(xx - larguraDoRotulo(par[2]) / 2 + 3, a[2] + a[4] - 14), CORES.apoio)
    end
  end
  cursores(c, t, a, emX, deslocamento, totalM)
end

-- C.1: as duas velocidades pela distância, com as freadas e as mínimas marcadas.
local function desenharAVelocidade(c, t, a)
  local emX = moldura(c, a, 'velocidade (km/h) pela distância (m)')
  local vel = c.velocidades
  local v0, v1 = math.huge, -math.huge
  for _, serie in ipairs({ vel.voce, vel.referencia }) do
    for _, x in ipairs(serie) do v0, v1 = math.min(v0, x), math.max(v1, x) end
  end
  local function emY(x) return a[2] + a[4] - 6 - (a[4] - 24) * (x - v0) / math.max(v1 - v0, 1) end
  for _, par in ipairs({ { vel.referencia, CORES.fantasma }, { vel.voce, CORES.vermelho } }) do
    ui.pathClear()
    for i, x in ipairs(par[1]) do ui.pathLineTo(vec2(emX((i - 1) * c.passoM), emY(x))) end
    ui.pathStroke(par[2], false, 1.5)
  end
  local function naSerie(serie, dm)
    return serie[math.min(#serie, math.max(1, math.floor(dm / c.passoM + 0.5) + 1))]
  end
  local freadas = type(c.freadas) == 'table' and c.freadas or {}
  for _, par in ipairs({ { freadas.voce, vel.voce, CORES.vermelho }, { freadas.referencia, vel.referencia, CORES.fantasma } }) do
    local m = par[1]
    if type(m) == 'table' and tonumber(m.dM) then
      local xx, yy = emX(m.dM), emY(naSerie(par[2], m.dM))
      ui.drawLine(vec2(xx, yy - 6), vec2(xx, yy + 6), par[3], 3)
    end
  end
  if type(c.minimas) == 'table' then
    for _, par in ipairs({ { c.minimas.voce, vel.voce, CORES.vermelho }, { c.minimas.referencia, vel.referencia, CORES.fantasma } }) do
      local m = par[1]
      if type(m) == 'table' and tonumber(m.dM) then
        ui.drawCircleFilled(vec2(emX(m.dM), emY(naSerie(par[2], m.dM))), 3.5, par[3], 12)
      end
    end
  end
  cursores(c, t, a, emX)
end

-- ── a grade da sessão (pedido 43, C.4), nos boxes ───────────────────────

local function lerAGrade(t)
  if rp.gradeSemRota or t - rp.gradeLidaEm < GRADEC.LEITURA_S then return end
  rp.gradeLidaEm = t
  pedirAoBackend(BACKEND .. '/api/radio/grade', function(err, r)
    if err or not r then return end
    if r.status == 404 then
      -- o backend do 0.5.0 não tem a rota: sem a grade, e sem pedir de novo
      rp.gradeSemRota = true
      log('replay: o backend não tem a grade da sessão (/api/radio/grade); a janela fica sem ela')
      return
    end
    if r.status ~= 200 then return end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and type(dados.voltas) == 'table' and type(dados.curvas) == 'table' then
      rp.grade = dados
    end
  end)
end

-- A altura que a grade ocupa (0 sem a grade): o título, o cabeçalho, as voltas e as de fora.
local function alturaDaGrade()
  local g = rp.grade
  if not g or #g.voltas == 0 then return 0 end
  local fora = type(g.fora) == 'table' and math.min(#g.fora, 2) or 0
  return 18 + 15 + 15 * math.min(#g.voltas, GRADEC.VOLTAS) + 13 * fora + 6
end

local function desenharAGrade(x0, y0, W, H)
  local g = rp.grade
  ui.drawRectFilled(vec2(x0, y0), vec2(x0 + W, y0 + H), CORES.fundoDoMapa, 6)
  ui.dwriteDrawText('Grade da sessão: a perda em cada curva (laranja perde, azul ganha; contorno: citada)', 10,
    vec2(x0 + 6, y0 + 3), CORES.apoio)
  local nc = #g.curvas
  local cw = (W - 40 - 6) / math.max(nc, 1)
  local fonte = math.min(10, cw / 3.6)
  local y = y0 + 18
  for k, nome in ipairs(g.curvas) do
    ui.dwriteDrawText(tostring(nome), fonte, vec2(x0 + 40 + (k - 1) * cw + 2, y), CORES.fraco)
  end
  y = y + 15
  local citadas = {}
  for _, c in ipairs(type(g.citadas) == 'table' and g.citadas or {}) do
    citadas[tostring(c.volta) .. ':' .. tostring(c.curva)] = true
  end
  local primeira = math.max(1, #g.voltas - GRADEC.VOLTAS + 1)
  for i = primeira, #g.voltas do
    local v = g.voltas[i]
    ui.dwriteDrawText('volta ' .. tostring(v.volta), fonte, vec2(x0 + 4, y + 1), CORES.texto)
    for k = 1, nc do
      local p = tonumber(v.perdas[k])
      local a = vec2(x0 + 40 + (k - 1) * cw + 1, y)
      local b = vec2(x0 + 40 + k * cw - 1, y + 13)
      if p then
        local forca = 0.15 + 0.75 * math.min(1, math.abs(p) / GRADEC.PERDA_FORTE_S)
        ui.drawRectFilled(a, b, comAlfa(p >= 0 and CORES.perda or CORES.ganho, forca), 2)
        local texto = (p < 0 and '−' or '') .. decimal(math.abs(p), 2) .. ' s'
        ui.dwriteDrawText(texto, fonte, vec2(a.x + 2, y + 1), math.abs(p) > 0.6 and CORES.fundo or CORES.texto)
      end
      if citadas[tostring(v.volta) .. ':' .. tostring(g.curvas[k])] then
        ui.drawRect(a, b, CORES.vermelho, 2, nil, 2)
      end
    end
    y = y + 15
  end
  if type(g.fora) == 'table' then
    for i = 1, math.min(#g.fora, 2) do
      local f = g.fora[#g.fora - i + 1]
      local citadas = type(f.citadas) == 'table' and #f.citadas > 0 and ('; citada: ' .. table.concat(f.citadas, ', ')) or ''
      ui.dwriteDrawText('fora: volta ' .. tostring(f.volta) .. ': ' .. tostring(f.motivo) .. citadas, 10, vec2(x0 + 6, y), CORES.fraco)
      y = y + 13
    end
  end
end

-- Nos boxes, a janela cresce (e volta ao tamanho de antes na saída). A janela é achada pelo título.
local function aJanelaDoReplay()
  if ac.accessAppWindow == nil or ac.getAppWindows == nil then return nil end
  if not rp.janela then
    local ok, janelas = pcall(ac.getAppWindows)
    if ok and type(janelas) == 'table' then
      for _, j in ipairs(janelas) do
        if type(j.title) == 'string' and j.title:find('Replay da curva', 1, true) then
          local okA, acesso = pcall(ac.accessAppWindow, j.name)
          if okA and acesso then rp.janela = acesso end
        end
      end
    end
    if not rp.janela and not rp.avisouTamanho then
      log('replay: não achei a janela do replay; ela não abre sozinha nos boxes e fica no tamanho dela')
      rp.avisouTamanho = true
    end
  end
  return rp.janela
end

local function aumentarNosBoxes(aumentar)
  local janela = aJanelaDoReplay()
  if not janela then return end
  pcall(function()
    if aumentar then
      rp.tamanhoOriginal = janela:size()
      janela:resize(rp.tamanhoOriginal * REPLAY_AUMENTO_NOS_BOXES)
    elseif rp.tamanhoOriginal then
      janela:resize(rp.tamanhoOriginal)
      rp.tamanhoOriginal = nil
    end
  end)
end

local function estaNosBoxes()
  local okC, carro = pcall(ac.getCar, 0)
  local okS, sim = pcall(ac.getSim)
  return (okC and carro and (carro.isInPitlane or carro.isInPit)) or (okS and sim and sim.isPaused) or false
end

-- Pedido 45 (E.1): nos boxes ou com o jogo pausado, a janela do replay aparece, mesmo desligada, e volta
-- como estava na saída. Fora do desenho da janela: uma janela desligada não é chamada.
local function vigiarOsBoxes()
  local noBox = estaNosBoxes() and true or false
  if noBox == rp.vigiado then return end
  local primeira = rp.vigiado == nil
  rp.vigiado = noBox
  if primeira and not noBox then return end
  local janela = aJanelaDoReplay()
  if janela then
    pcall(function()
      if noBox then
        rp.estavaVisivel = janela:visible()
        janela:setVisible(true)
      elseif rp.estavaVisivel == false then
        janela:setVisible(false)
      end
    end)
  end
  aumentarNosBoxes(noBox)
  log('replay: ' .. (noBox and 'nos boxes: a janela abre' or 'fora dos boxes: a janela volta como estava'))
end

-- ── as voltas da sessão, nos boxes (pedido 45, Parte E) ─────────────────

local LISTAC = {                 -- numa tabela: o limite de 200 variáveis locais do Lua (pedido 52, 22/11)
  LINHA = 16,
  CABECALHO = 34,
  RODAPE = 18,
  COLUNAS = 172,                 -- o número, o tempo e a diferença
}
local ESTADOS_DA_VOLTA = { valida = 'válida', invalida = 'inválida', rodada = 'rodada', ia = 'IA', incompleta = 'incompleta' }

local function lerAsVoltas(t)
  if bx.semRota or t - bx.lidaEm < GRADEC.LEITURA_S then return end
  bx.lidaEm = t
  pedirAoBackend(BACKEND .. '/api/radio/voltas', function(err, r)
    if err or not r then return end
    if r.status == 404 then
      -- O backend do 0.5.0 e do 0.6.0 não tem a rota: a janela mostra o replay como hoje.
      bx.semRota = true
      log('replay: o backend não tem as voltas da sessão (/api/radio/voltas); a janela fica como antes')
      return
    end
    if r.status ~= 200 then return end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and type(dados.voltas) == 'table' then bx.lista = dados end
  end)
end

-- Um replay por vez, só daqui (nos boxes ou com o jogo pausado).
local function tocarAVolta(t, volta, curva)
  if bx.carregando then return end
  bx.carregando = true
  bx.motivo = nil
  local url = BACKEND .. '/api/radio/replay-da-volta/' .. tostring(volta) .. (curva and ('?curva=' .. curva) or '')
  pedirAoBackend(url, function(err, r)
    bx.carregando = false
    if err or not r or r.status ~= 200 then
      bx.motivo = 'o backend não entregou o replay da volta ' .. tostring(volta)
      return
    end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and type(dados.curvas) == 'table' and #dados.curvas > 0 then
      bx.dados, bx.volta, bx.curva = dados.curvas, volta, curva
      bx.inicio = relogio()
      bx.saltoS = nil
    end
  end)
end

-- E.6: o app do jogo só faz o pedido ao backend local; o backend avisa o app do Windows.
local function abrirNoApp()
  if not bx.volta then return end
  local corpo = '{"volta":' .. tostring(bx.volta) .. (bx.curva and (',"curva":"' .. bx.curva .. '"') or '') .. '}'
  bx.aviso, bx.avisoAte = 'pedindo ao app do Windows...', relogio() + 5
  pedirAoBackend(BACKEND .. '/api/radio/abrir-no-app', function(err, r)
    bx.avisoAte = relogio() + 8
    if err or not r or r.status ~= 200 then
      bx.aviso = 'o backend não respondeu ao pedido'
      return
    end
    local ok, dados = pcall(JSON.parse, r.body)
    if ok and type(dados) == 'table' and dados.entregue then
      bx.aviso = 'aberto no app do Windows: o jogo pode ir para segundo plano'
    else
      bx.aviso = 'o app do Windows está fechado'
    end
    log('replay: abrir no app, volta ' .. tostring(bx.volta) .. ': ' .. tostring(bx.aviso))
  end, corpo)
end

-- A curva em que "você" está, na volta inteira (a célula acesa).
local function curvaNoTempo(c, t)
  if type(c.curvasNaVolta) ~= 'table' or not tonumber(c.passoM) then return nil end
  local d = distanciaNoTempo(c.linhas.voce, t, c.passoM)
  for _, x in ipairs(c.curvasNaVolta) do
    if x.inicioM <= x.fimM and d >= x.inicioM and d <= x.fimM then return x.curva end
    if x.inicioM > x.fimM and (d >= x.inicioM or d <= x.fimM) then return x.curva end
  end
  return nil
end

-- A lista das voltas e a grade: um clique na volta toca a volta inteira; um clique numa célula toca
-- a curva (ou, na volta inteira que está tocando, pula para a curva). A lista rola com a roda do mouse.
local function desenharAsVoltas(t, x0, y0, W, H, acesa)
  local g = bx.lista
  ui.drawRectFilled(vec2(x0, y0), vec2(x0 + W, y0 + H), CORES.fundoDoMapa, 6)
  local mouse = ui.mouseLocalPos()
  local dentro = ui.windowHovered() and mouse.x >= x0 and mouse.x <= x0 + W and mouse.y >= y0 and mouse.y <= y0 + H
  local clicou = dentro and ui.mouseClicked(ui.MouseButton.Left)

  -- O botão, com o aviso de que o jogo vai para segundo plano.
  local fechado = g.appDoWindowsAberto == false
  local rotuloDoBotao = fechado and 'App do Windows fechado' or 'Abrir no app'
  local larguraDoBotao = larguraDoRotulo(rotuloDoBotao) + 10
  local bx0, by0, bx1, by1 = x0 + W - larguraDoBotao - 6, y0 + 2, x0 + W - 6, y0 + 17
  local noBotao = dentro and mouse.x >= bx0 and mouse.x <= bx1 and mouse.y >= by0 and mouse.y <= by1
  local podeAbrir = bx.volta ~= nil
  ui.drawRectFilled(vec2(bx0, by0), vec2(bx1, by1), (noBotao and podeAbrir) and CORES.vermelho or CORES.painel, 3)
  ui.dwriteDrawText(rotuloDoBotao, 11, vec2(bx0 + 7, by0 + 1), podeAbrir and CORES.texto or CORES.fraco)
  if clicou and noBotao and podeAbrir then abrirNoApp() end
  local aviso = (bx.aviso and t < bx.avisoAte) and bx.aviso
    or (podeAbrir and 'abre esta volta no app do Windows; o jogo vai para segundo plano' or 'escolha uma volta ou uma célula')
  ui.dwriteDrawText('Voltas da sessão · ' .. aviso, 10, vec2(x0 + 6, y0 + 4), CORES.apoio)

  -- O cabeçalho das curvas.
  local nc = #g.curvas
  local cw = (W - LISTAC.COLUNAS - 8) / math.max(nc, 1)
  local fonte = math.min(10, cw / 3.6)
  local colunaDasCelulas = x0 + LISTAC.COLUNAS
  for k, nome in ipairs(g.curvas) do
    ui.dwriteDrawText(tostring(nome), fonte, vec2(colunaDasCelulas + (k - 1) * cw + 2, y0 + 19), CORES.fraco)
  end
  local topoDasLinhas, altura = y0 + LISTAC.CABECALHO, H - LISTAC.CABECALHO - LISTAC.RODAPE
  local conteudo = LISTAC.LINHA * #g.voltas
  local maximo = math.max(0, conteudo - altura)
  if dentro then
    local roda = tonumber(ui.mouseWheel()) or 0
    if roda ~= 0 then bx.rolagem = bx.rolagem - roda * LISTAC.LINHA * 2 end
  end
  bx.rolagem = math.max(0, math.min(maximo, bx.rolagem))
  local recorte = ui.pushClipRect ~= nil and ui.popClipRect ~= nil
  if recorte then ui.pushClipRect(vec2(x0, topoDasLinhas), vec2(x0 + W, topoDasLinhas + altura), true) end
  local sobre = nil
  for i, v in ipairs(g.voltas) do
    local y = topoDasLinhas + (i - 1) * LISTAC.LINHA - bx.rolagem
    if y + LISTAC.LINHA >= topoDasLinhas and y <= topoDasLinhas + altura then
      local naLinha = dentro and mouse.y >= y and mouse.y < y + LISTAC.LINHA and mouse.y >= topoDasLinhas and mouse.y < topoDasLinhas + altura
      local selecionada = bx.volta == v.volta
      if selecionada or naLinha then
        ui.drawRectFilled(vec2(x0, y), vec2(x0 + W, y + LISTAC.LINHA), comAlfa(CORES.branco, selecionada and 0.14 or 0.07), 0)
      end
      if naLinha then sobre = v end
      local temReplay = v.temReplay == true
      local corTexto = temReplay and CORES.texto or CORES.fraco
      ui.dwriteDrawText('V' .. tostring(v.volta), 10, vec2(x0 + 6, y + 2), corTexto)
      if tonumber(v.tempoS) then
        ui.dwriteDrawText(tempoDeVolta(tonumber(v.tempoS)), 10, vec2(x0 + 32, y + 2), corTexto)
      end
      local d = tonumber(v.difMelhorS)
      if d then
        local melhor = g.melhorVolta == v.volta
        ui.dwriteDrawText(melhor and 'melhor' or ((d >= 0 and '+' or '−') .. decimal(math.abs(d), 3)), 10, vec2(x0 + 82, y + 2),
          melhor and CORES.ganho or CORES.apoio)
      end
      local nomeDoEstado = ESTADOS_DA_VOLTA[v.estado] or tostring(v.estado)
      ui.dwriteDrawText(nomeDoEstado, 9, vec2(x0 + 124, y + 3), v.estado == 'valida' and CORES.fraco or CORES.perda)
      local temCelulas = false
      for k = 1, nc do
        local p = tonumber(v.perdas[k])
        if p then
          temCelulas = true
          local a = vec2(colunaDasCelulas + (k - 1) * cw + 1, y + 1)
          local b = vec2(colunaDasCelulas + k * cw - 1, y + LISTAC.LINHA - 1)
          local forca = 0.15 + 0.75 * math.min(1, math.abs(p) / GRADEC.PERDA_FORTE_S)
          ui.drawRectFilled(a, b, comAlfa(p >= 0 and CORES.perda or CORES.ganho, forca), 2)
          ui.dwriteDrawText((p < 0 and '−' or '') .. decimal(math.abs(p), 2), fonte, vec2(a.x + 2, y + 2),
            math.abs(p) > 0.6 and CORES.fundo or CORES.texto)
          local citada = false
          for _, nome in ipairs(type(v.citadas) == 'table' and v.citadas or {}) do
            if nome == g.curvas[k] then citada = true end
          end
          if citada then ui.drawRect(a, b, CORES.vermelho, 2, nil, 1.5) end
          if selecionada and (acesa == g.curvas[k] or bx.curva == g.curvas[k]) then
            ui.drawRect(a, b, CORES.branco, 2, nil, 2)
          end
        end
      end
      if not temCelulas then
        ui.dwriteDrawText(corte(v.motivo, 70), 9, vec2(colunaDasCelulas + 2, y + 3), CORES.fraco)
      end
      if clicou and naLinha then
        if temReplay then
          local k = math.floor((mouse.x - colunaDasCelulas) / cw) + 1
          local curva = (temCelulas and k >= 1 and k <= nc) and g.curvas[k] or nil
          local daInteira = bx.dados and bx.dados[1] and bx.dados[1].voltaInteira and bx.volta == v.volta
          if curva and daInteira then
            -- Na volta inteira, um clique numa curva pula para ela.
            for _, x in ipairs(bx.dados[1].curvasNaVolta or {}) do
              if x.curva == curva then bx.saltoS = tonumber(x.tempoS) or 0; bx.inicio = t - REPLAY_ENQUADRAR_S - REPLAY_APROXIMAR_S end
            end
          else
            tocarAVolta(t, v.volta, curva)
          end
        else
          bx.motivo = 'volta ' .. tostring(v.volta) .. ': ' .. tostring(v.motivo)
        end
      end
    end
  end
  if recorte then ui.popClipRect() end
  local rodape = sobre and ('volta ' .. tostring(sobre.volta) .. ': ' .. tostring(sobre.motivo))
    or bx.motivo or (bx.carregando and 'lendo o replay...' or 'clique na volta para a volta inteira; numa célula, para a curva')
  ui.dwriteDrawText(corte(rodape, 110), 10, vec2(x0 + 6, y0 + H - LISTAC.RODAPE + 3), CORES.fraco)
end

local desenharOReplay

-- Chamada a cada quadro pela janela do replay (manifest.ini, FUNCTION_MAIN).
function replay(dt)
  local tamanho = ui.windowSize()
  naJanelaInteira(tamanho.x, tamanho.y, desenharOReplay, dt)
end

desenharOReplay = function(dt)
  local t = relogio()
  rp.ultimoQuadro = t
  local tamanho = ui.windowSize()
  if CALADO or not APROXIMADO then
    local falta = CALADO and FALTA or (#FALTA_NO_MINIMAPA > 0 and FALTA_NO_MINIMAPA or FALTA_NO_APROXIMADO)
    desenharAviso('Replay da curva: esta versão do CSP não tem ' .. table.concat(falta, ', ') .. '.', tamanho)
    return
  end
  local W, H = tamanho.x, tamanho.y
  registrarAsMedidas('replay', W, H)
  local noBox = estaNosBoxes() and true or false
  if noBox ~= rp.noBox then
    rp.noBox = noBox
    rp.inicioNoBox = t
    if not noBox then bx.dados, bx.volta, bx.curva, bx.motivo = nil, nil, nil, nil end
  end
  local x0, y0, x1, y1 = areaVisivel(W, H)
  -- Pedido 45: nos boxes, as voltas da sessão, se a rota existir.
  local comAsVoltas = false
  local altVoltas = 0
  if noBox then
    lerAsVoltas(t)
    if bx.lista and not bx.semRota then
      comAsVoltas = true
      altVoltas = math.min((y1 - y0) * 0.5, LISTAC.CABECALHO + LISTAC.RODAPE + LISTAC.LINHA * math.max(#bx.lista.voltas, 3))
    end
  end
  local curvas, inicio, repetir, disponivel = nil, 0, false, nil
  if comAsVoltas and bx.dados then
    curvas, inicio, repetir = bx.dados, bx.inicio, true
  elseif noBox and rp.ultimaAnalise and rp.dados[rp.ultimaAnalise] then
    curvas, inicio, repetir = rp.dados[rp.ultimaAnalise], rp.inicioNoBox, true
  elseif rp.atual and t < rp.ateQuando and rp.dados[rp.atual] then
    curvas, inicio = rp.dados[rp.atual], rp.inicio
    disponivel = rp.ateQuando - rp.inicio
  end
  -- A roda do mouse muda o zoom, como no mapa aproximado (sobre a lista, ela rola a lista).
  if ui.windowHovered() then
    local m = ui.mouseLocalPos()
    if not comAsVoltas or m.y < y1 - altVoltas then
      local roda = tonumber(ui.mouseWheel()) or 0
      if roda ~= 0 then rp.zoom = math.max(ZOOM_MINIMO_M, math.min(ZOOM_MAXIMO_M, rp.zoom * (roda > 0 and 0.87 or 1.15))) end
    end
  end
  if not curvas then
    if comAsVoltas then
      local vazia = #bx.lista.voltas == 0
      ui.drawRectFilled(vec2(x0, y0), vec2(x1, y1 - altVoltas), CORES.fundoDoMapa, 6)
      caixa(vazia and 'nenhuma volta fechada nesta sessão' or 'escolha uma volta ou uma célula na lista para tocar o replay',
        13, vec2(x0 + 14, y0 + 14), vec2(x1 - 10, y1 - altVoltas - 6), CORES.apoio)
      desenharAsVoltas(t, x0, y1 - altVoltas, x1 - x0, altVoltas, nil)
    elseif noBox then
      ui.drawRectFilled(vec2(x0, y0), vec2(x1, y1), CORES.fundoDoMapa, 6)
      -- Um backend sem a rota nova (0.5.0 e 0.6.0) não sabe das voltas: a janela só não tem análise ainda.
      local texto = bx.semRota and 'nos boxes: ainda sem uma análise para repetir' or 'nenhuma volta fechada nesta sessão'
      caixa(texto, 13, vec2(x0 + 14, y0 + 14), vec2(x1 - 10, y1 - 6), CORES.apoio)
    end
    return
  end
  -- Cada curva citada, uma depois da outra (e de novo, nos boxes). O plano do tempo de cada uma é
  -- feito uma vez: a câmera lenta só entra se couber no que resta da janela de rádio.
  if rp.planosDe ~= curvas or rp.planosCom ~= disponivel then
    rp.planosDe, rp.planosCom, rp.planos = curvas, disponivel, {}
    local resta = disponivel
    for k, c in ipairs(curvas) do
      local p = planoDoTempo(c, resta)
      rp.planos[k] = p
      if resta then resta = math.max(0, resta - p.totalReal - REPLAY_PAUSA_NO_FIM_S) end
    end
  end
  local total = 0
  for _, p in ipairs(rp.planos) do total = total + p.totalReal + REPLAY_PAUSA_NO_FIM_S end
  local tc = t - inicio
  if repetir and total > 0 then tc = tc % total end
  local i = 1
  while i < #curvas and tc > rp.planos[i].totalReal + REPLAY_PAUSA_NO_FIM_S do
    tc = tc - rp.planos[i].totalReal - REPLAY_PAUSA_NO_FIM_S
    i = i + 1
  end
  local c = curvas[i]
  local tempo = math.min(tempoNoReplay(rp.planos[i], tc), tonumber(c.duracaoS) or 0)
  if comAsVoltas and bx.saltoS then
    -- A volta inteira depois de um clique numa curva: o tempo anda a partir dela.
    tempo = math.min(bx.saltoS + math.max(0, tc - REPLAY_ENQUADRAR_S - REPLAY_APROXIMAR_S), tonumber(c.duracaoS) or 0)
  end
  -- Pedido 43: nos boxes, a grade da sessão embaixo (se o replay ainda ficar com o mínimo).
  local altGrade = altVoltas
  if noBox and not comAsVoltas then
    lerAGrade(t)
    altGrade = alturaDaGrade()
    if (y1 - y0) - altGrade < REPLAY_MINIMO then altGrade = 0 end
  end
  local d = dividirAJanela(x0, y0, x1 - x0, y1 - y0 - altGrade, temVisuais(c))
  local r = d.replay
  desenharACurva(c, tempo, tc, r[1], r[2], r[3], r[4])
  if d.pedal then desenharOPedal(c, tempo, d.pedal) end
  if d.diferenca then desenharADiferenca(c, tempo, d.diferenca) end
  if d.velocidade then desenharAVelocidade(c, tempo, d.velocidade) end
  if comAsVoltas then
    desenharAsVoltas(t, x0, y1 - altVoltas, x1 - x0, altVoltas, curvaNoTempo(c, tempo))
  elseif altGrade > 0 then
    desenharAGrade(x0, y1 - altGrade, x1 - x0, altGrade)
  end
  if noBox and not comAsVoltas then
    ui.dwriteDrawText('nos boxes: a última análise, em repetição', 11, vec2(r[1] + 10, r[2] + r[4] - 18), CORES.apoio)
  end
end

-- ── o engenheiro (pedido 52, ADR 0033) ──────────────────────────────────
--
-- A quinta janela (ADR 0033, emenda de 21/11): a ficha da curva de foco, escrita, a volta toda, com a distância
-- até o ponto de frenagem; depois da linha, a conferência do foco; sem foco, "Esperando uma volta que conte" e o
-- motivo da última volta descartada; na volta lenta, a lista inteira com os valores. O foco, a ficha e as falas
-- planejadas vêm do backend (`/api/radio/engenheiro`), uma vez por segundo. A posição do carro na volta é a do
-- minimapa: o ponto da volta de referência mais perto do carro.
--
-- A voz (emenda de 20/11, itens 1 e 2): o app baixa antes o áudio da ficha e do lembrete e toca cada um no quadro
-- em que o carro passa o `sFala`, sem esperar a rede; o cartão que estiver na tela sai e a fala em andamento é
-- cortada. A contagem de bipes (emenda de 21/11, item 12): três bipes nos `sBipes` do foco, os dois primeiros com
-- o `bipe.wav` e o último com o `bipe_agudo.wav`, em players próprios.
--
-- A marca na pista (emenda de 21/11, item 13): onde o CSP tem `render.on`, `render.quad` e
-- `physics.raycastTrack`, uma faixa no asfalto, na cor do fantasma, no ponto de frenagem da curva de foco, a
-- partir de 400 m antes dele até o carro passar. Sem isso, a janela mostra a contagem 3-2-1 até o ponto.

-- As constantes do engenheiro numa tabela só: o Lua aceita no máximo 200 variáveis locais no nível de cima do
-- arquivo, e o app chegou a 201 na 0.9.0 ("main function has more than 200 local variables"; o CSP não carregou).
local ENGC = {
  PERIODO_S = 1,
  CONFERENCIA_S = 8,          -- depois da linha, o sinal da conferência fica isto na janela
  ABERTA_S = 2,               -- a janela (ou a marca) desenhada há menos disto
  MARCA_COMPRIMENTO_M = 1.5,
  MARCA_LARGURA_M = 6,
  MARCA_ALTURA_M = 0.04,      -- um pouco acima do asfalto, para não piscar com ele
  MARCA_ANTES_M = 400,        -- a marca aparece 400 m antes do ponto...
  MARCA_DEPOIS_M = 5,         -- ...e some 5 m depois dele
  SALTO_M = 200,              -- o carro andou mais que isto num quadro (boxes, reinício): nada dispara
  ESPERA_DO_SOM_S = 3,        -- o disparo sem som depois disto vai para o log como falha
  VOLUME_DO_BIPE = 1.0,
  ESPERA_PELO_ENDERECO_S = 1.2,  -- 02/12 a tarde: sem a posicao andar nesse tempo, toca o arquivo baixado
}

local FALTA_NA_MARCA = conferir({
  { render, 'render', 'on' }, { render, 'render', 'quad' }, { physics, 'physics', 'raycastTrack' },
})
local MARCA_3D = MINIMAPA and #FALTA_NA_MARCA == 0

local eng = {
  dados = nil, pedindo = false, ultimoQuadro = -100, versao = nil,
  voltaDaConferencia = nil, conferenciaEm = -100, alturas = {}, s = nil, iCarro = nil, avisouFalta = false,
  sAnterior = nil, audios = {}, baixando = {}, disparo = nil, bipes = {}, avisouBipe = false,
  aviso = nil, avisoAte = -100,
  TITULO_DA_FALA = { ficha = 'ficha · ', lembrete = 'lembrete · ', retorno = 'retorno · ' },
}

-- O áudio de cada fala planejada é baixado antes (ADR 0033, emenda de 20/11, item 2), para a subpasta voz.
local function baixarAsFalas(d)
  if not PASTA_DA_VOZ or type(d.falas) ~= 'table' then return end
  for _, f in ipairs(d.falas) do
    local chave = tostring(f.chave or '')
    if chave ~= '' and type(f.audio) == 'string' and not eng.audios[chave] and not eng.baixando[chave] then
      eng.baixando[chave] = true
      pedirAoBackend(BACKEND .. f.audio, function(err, r)
        eng.baixando[chave] = nil
        if err or not r or r.status ~= 200 or type(r.body) ~= 'string' then return end
        local arquivo = PASTA_DA_VOZ .. '\\eng_' .. chave .. '.wav'
        local ok, salvou = pcall(io.save, arquivo, r.body)
        if ok and salvou then eng.audios[chave] = arquivo end
      end)
    end
  end
end

-- O foco e as falas planejadas, uma vez por segundo, com a janela aberta ou não (a voz não depende dela).
local function lerOEngenheiro()
  if CALADO or eng.pedindo then return end
  eng.pedindo = true
  pedirAoBackend(BACKEND .. '/api/radio/engenheiro', function(err, r)
    eng.pedindo = false
    if err or not r or r.status ~= 200 then return end
    local ok, d = pcall(JSON.parse, r.body)
    if not ok or type(d) ~= 'table' then return end
    local c = d.ultimaConferencia
    if type(c) == 'table' and c.volta ~= nil and c.volta ~= eng.voltaDaConferencia then
      eng.voltaDaConferencia = c.volta
      eng.conferenciaEm = relogio()
    end
    eng.dados = d
    if d.versao ~= eng.versao then
      eng.versao = d.versao
      baixarAsFalas(d)
    end
  end)
end

-- O s do carro na volta: o ponto da volta de referência mais perto (projetado no segmento), com o passo dela.
local function sDoCarro(carro)
  local ref = mini.referencia
  local L = tonumber(mini.comprimento) or 0
  if not ref or not carro or L <= 0 then return nil end
  local pontos = ref.pontos
  local n = #pontos
  if n < 2 then return nil end
  local x, z = carro.position.x, carro.position.z
  local function procurar(de, ate)
    local melhor, im, um = math.huge, nil, 0
    for i = de, ate do
      local p, q = pontos[i], pontos[i + 1]
      local dx, dz = q[1] - p[1], q[2] - p[2]
      local l2 = dx * dx + dz * dz
      local u = 0
      if l2 > 0 then u = math.max(0, math.min(1, ((x - p[1]) * dx + (z - p[2]) * dz) / l2)) end
      local ex, ez = p[1] + dx * u - x, p[2] + dz * u - z
      local d2 = ex * ex + ez * ez
      if d2 < melhor then melhor, im, um = d2, i, u end
    end
    return melhor, im, um
  end
  local d2, i, u = math.huge, nil, 0
  if eng.iCarro then
    d2, i, u = procurar(math.max(1, eng.iCarro - 8), math.min(n - 1, eng.iCarro + 25))
  end
  if d2 > 30 * 30 then d2, i, u = procurar(1, n - 1) end
  eng.iCarro = i
  if not i or d2 > LONGE_DA_REFERENCIA_M * LONGE_DA_REFERENCIA_M then return nil end
  return ((i - 1 + u) * L / n) % L
end

local function aFrente(de, ate, L)
  return (ate - de) % L
end

local function oFoco()
  local d = eng.dados
  if d and type(d.foco) == 'table' then return d.foco end
  return nil
end

-- A fala nunca espera (ADR 0033, emenda de 20/11, item 1): o cartão que estiver na tela sai, a fala em
-- andamento é cortada, e a ficha (ou o lembrete) toca do arquivo já baixado (ou, sem ele, pelo endereço).
local function tocarOAviso(f, s)
  local t = relogio()
  if voz.tentativa then voz.tentativa = nil end
  -- 02/12 a tarde, item 2: a mensagem do radio que estava sendo dita volta para a frente da fila, inteira
  local cortada = estado.atual
  if cortada and cortada.origem ~= 'aviso' and t < estado.ateQuando then
    table.insert(estado.fila, 1, cortada)
    log('engenheiro: a mensagem ' .. tostring(cortada.id) .. ' foi cortada e voltou para a frente da fila')
  end
  pcall(function() if estado.player then estado.player:pause() end end)
  estado.atual = nil
  local trechos = type(f.trechos) == 'table' and f.trechos or {}
  local nomes = {}
  local tabela = eng.dados and type(eng.dados.nomesDasCurvas) == 'table' and eng.dados.nomesDasCurvas.curvas or {}
  for i, tr in ipairs(trechos) do
    nomes[i] = type(tabela[tr]) == 'table' and tabela[tr].escrito or tr
  end
  local texto = tostring(f.texto or '')
  local m = { id = 'eng_' .. tostring(f.chave), origem = 'aviso',
              titulo = 'Engenheiro · ' .. (eng.TITULO_DA_FALA[f.tipo] or 'ficha · ') .. table.concat(nomes, ' · '),
              texto = texto, duracaoS = tonumber(f.duracaoS) or 3, recebidaEm = t }
  estado.atual = m
  estado.inicio = t
  estado.ateQuando = t + math.max(CARTAO_MINIMO_S, m.duracaoS + FOLGA_DEPOIS_DA_VOZ_S)
  -- 02/12 a tarde, item 1: pelo endereco, o caminho das mensagens do radio; o arquivo baixado e a reserva
  local arquivo = eng.audios[tostring(f.chave)]
  local url = type(f.audio) == 'string' and (BACKEND .. f.audio) or nil
  local fonte = url or arquivo
  local ok, erro = false, 'sem áudio'
  if fonte then ok, erro = tocarDe(fonte) end
  eng.disparo = { t = t, s = s, chave = f.chave, trechos = (f.tipo or 'fala') .. ' ' .. table.concat(trechos, ','),
                  arquivo = arquivo, pelaUrl = fonte == url and url ~= nil }
  log('engenheiro: ' .. tostring(f.tipo or 'fala') .. ' ' .. table.concat(trechos, ',') .. ' disparada em s=' .. decimal(s, 1)
    .. (fonte == url and url and ' (pelo endereço)' or ' (arquivo baixado)') .. (ok and '' or (': falhou: ' .. tostring(erro))))
end

-- Os dois sons da contagem (emenda de 21/11, item 12): `bipe.wav` e `bipe_agudo.wav`, cada um no seu player.
local function playerDoBipe(arquivo)
  if eng.bipes[arquivo] or not PASTA then return eng.bipes[arquivo] end
  local ok, player = pcall(ui.MediaPlayer, nil, { use3D = false, reverbResponse = false })
  if ok and player then
    pcall(function()
      player:setSource(PASTA .. '\\' .. arquivo)
      player:setVolume(ENGC.VOLUME_DO_BIPE)
      player:setAutoPlay(false)
    end)
    eng.bipes[arquivo] = player
  end
  return eng.bipes[arquivo]
end

local function tocarOBipe(foco, j, n, s)
  local agudo = j == n
  local player = playerDoBipe(agudo and 'bipe_agudo.wav' or 'bipe.wav')
  if not player then
    if not eng.avisouBipe then log('engenheiro: o bipe não tocou (o CSP não criou o player)') end
    eng.avisouBipe = true
    return
  end
  pcall(function()
    player:setCurrentTime(0)
    player:play()
  end)
  log('engenheiro: bipe ' .. j .. ' de ' .. n .. (agudo and ' (agudo)' or '') .. ' ' .. tostring(foco.trecho) .. ' em s='
    .. decimal(s, 1) .. ' (ponto ' .. tostring(foco.sBipes[j]) .. ')')
end

-- A cada quadro (ADR 0033, emenda de 20/11, item 2; emenda de 21/11, item 12): o carro passou o `sFala` da ficha
-- ou do lembrete, ou o ponto de um bipe? Toca na hora, sem esperar a rede.
local function acompanharOsAvisos()
  local d = eng.dados
  if not d or d.disponivel == false then return end
  local okC, carro = pcall(ac.getCar, 0)
  if not okC or not carro then return end
  local L = tonumber(d.comprimentoM) or tonumber(mini.comprimento) or 0
  local s = sDoCarro(carro)
  if not s or L <= 0 then eng.sAnterior = nil return end
  local antes = eng.sAnterior
  eng.sAnterior = s
  eng.s = s
  -- o começo do som do último disparo: a latência real vai para o log
  local dp = eng.disparo
  if dp and not dp.tocou then
    local okT, posicao = pcall(function() return estado.player:currentTime() end)
    -- 02/12 a tarde, item 1: so vale a posicao que andou depois do disparo (nao a da mensagem anterior)
    local desde = relogio() - (dp.tReinicio or dp.t)
    if okT and type(posicao) == 'number' and posicao > 0.05 and posicao < desde + 0.3 then
      dp.tocou = true
      log('engenheiro: ' .. dp.trechos .. ' tocou ' .. decimal(relogio() - dp.t, 2) .. ' s depois do disparo'
        .. (dp.pelaUrl and ' (pelo endereço)' or ' (arquivo baixado)') .. '; s='
        .. decimal(s, 1) .. ' (disparo em ' .. decimal(dp.s, 1) .. ')')
    elseif dp.pelaUrl and dp.arquivo and desde > ENGC.ESPERA_PELO_ENDERECO_S then
      dp.pelaUrl, dp.tReinicio = false, relogio()
      local okA, erroA = tocarDe(dp.arquivo)
      log('engenheiro: ' .. dp.trechos .. ' sem som pelo endereço em ' .. decimal(ENGC.ESPERA_PELO_ENDERECO_S, 1)
        .. ' s; tocando o arquivo baixado' .. (okA and '' or (': falhou: ' .. tostring(erroA))))
    elseif relogio() - dp.t > ENGC.ESPERA_DO_SOM_S then
      dp.tocou = true
      log('engenheiro: ' .. dp.trechos .. ' sem som ' .. ENGC.ESPERA_DO_SOM_S .. ' s depois do disparo')
    end
  end
  if not antes then return end
  local andou = aFrente(antes, s, L)
  if andou <= 0 or andou > ENGC.SALTO_M then return end
  local function passou(alvo)
    alvo = tonumber(alvo)
    return alvo ~= nil and aFrente(antes, alvo, L) <= andou
  end
  if d.vozLiberada ~= false then
    for _, f in ipairs(type(d.falas) == 'table' and d.falas or {}) do
      if passou(f.sFala) then tocarOAviso(f, s) end
    end
  end
  -- a contagem de bipes de cada curva do escopo (decisões de 22/11, item 5); um backend antigo só manda a do foco
  local foco = oFoco()
  local contagens = type(d.contagens) == 'table' and d.contagens
    or ((foco and type(foco.sBipes) == 'table') and { { trecho = foco.trecho, sBipes = foco.sBipes } } or {})
  if d.bipe ~= false and not d.desligado then
    for _, c in ipairs(contagens) do
      if type(c.sBipes) == 'table' then
        local n = #c.sBipes
        for j, sb in ipairs(c.sBipes) do
          if passou(sb) then tocarOBipe(c, j, n, s) end
        end
      end
    end
  end
end

local function voltaLenta()
  local d = eng.dados
  if d and type(d.lenta) == 'table' and d.lenta.lenta then return true, d.lenta.motivo end
  if mini.difMelhor and mini.difMelhor >= (tonumber(d and d.voltaLentaS) or 5) then
    return true, decimal(mini.difMelhor, 1) .. ' s atrás da melhor da sessão'
  end
  return false, nil
end

local function contagem321(foco, s, L, carro)
  local v = (tonumber(carro.speedKmh) or 0) / 3.6
  if v < 3 or not tonumber(foco.sFreada) then return nil end
  local t = aFrente(s, tonumber(foco.sFreada), L) / v
  if t > 3 then return nil end
  return tostring(math.max(1, math.ceil(t)))
end

local desenharOEngenheiro

-- Chamada a cada quadro pela janela do engenheiro (manifest.ini, FUNCTION_MAIN).
function engenheiro(dt)
  local tamanho = ui.windowSize()
  naJanelaInteira(tamanho.x, tamanho.y, desenharOEngenheiro, dt)
end

-- As chaves do engenheiro (ADR 0033, decisões de 22/11, item 6): botões no pé da janela, que mudam a configuração
-- no backend (`POST /api/radio/engenheiro/config`). Ficam na tabela `eng` (e não como variáveis locais) por causa do
-- limite de 200 variáveis locais do Lua na função principal do arquivo.
eng.botao = function(x, y, texto, aceso)
  local w = larguraDoRotulo(texto) + 12
  local m = ui.mouseLocalPos()
  local em = ui.windowHovered() and m.x >= x and m.x <= x + w and m.y >= y and m.y <= y + 16
  ui.drawRectFilled(vec2(x, y), vec2(x + w, y + 16), (em or aceso) and CORES.vermelho or CORES.fundoDoMapa, 3)
  ui.dwriteDrawText(texto, 11, vec2(x + 6, y + 1), CORES.texto)
  return em and ui.mouseClicked(ui.MouseButton.Left), x + w + 6
end

eng.mudar = function(corpo)
  pedirAoBackend(BACKEND .. '/api/radio/engenheiro/config', function(err, r)
    if err or not r or r.status ~= 200 then
      log('engenheiro: o backend não aceitou a mudança das chaves')
      return
    end
    log('engenheiro: chaves mudadas: ' .. corpo)
  end, corpo)
end

eng.PROXIMO_NIVEL = { iniciante = 'amador', amador = 'pro', pro = 'iniciante' }
eng.PROXIMO_ESCOPO = { uma = 'algumas', algumas = 'inteira', inteira = 'uma' }
eng.NOME_DO_ESCOPO = { uma = 'uma curva', algumas = 'algumas curvas', inteira = 'volta inteira' }
eng.PROXIMO_TREINO = { [0] = 1, [1] = 3, [3] = 5, [5] = 8, [8] = 10, [10] = 0 }

-- Devolve a altura usada pelas chaves no pé da janela.
eng.desenharAsChaves = function(W, H)
  local d = eng.dados
  local c = d and d.config
  if type(c) ~= 'table' then return 0 end
  local y = H - 22
  local x = 20
  local clicou
  clicou, x = eng.botao(x, y, c.ligado == false and 'desligado' or 'ligado', c.ligado ~= false)
  if clicou then eng.mudar('{"ligado":' .. (c.ligado == false and 'true' or 'false') .. '}') end
  clicou, x = eng.botao(x, y, 'nível: ' .. tostring(c.nivel), false)
  if clicou then eng.mudar('{"nivel":"' .. (eng.PROXIMO_NIVEL[c.nivel] or 'amador') .. '"}') end
  clicou, x = eng.botao(x, y, eng.NOME_DO_ESCOPO[c.escopo] or tostring(c.escopo), false)
  if clicou then eng.mudar('{"escopo":"' .. (eng.PROXIMO_ESCOPO[c.escopo] or 'uma') .. '"}') end
  local bl = type(c.bloco) == 'table' and c.bloco or {}
  local x0 = tonumber(c.treinoVoltas) or 0
  local rotulo = x0 > 0 and ('bloco ' .. tostring(bl.feitas or 0) .. ' de ' .. tostring(x0) .. ' · recomeçar') or 'sem blocos'
  clicou, x = eng.botao(x, y, rotulo, false)
  if clicou and x0 > 0 then eng.mudar('{"iniciarTreino":true}') end
  clicou, x = eng.botao(x, y, '±', false)
  if clicou then eng.mudar('{"treinoVoltas":' .. tostring(eng.PROXIMO_TREINO[x0] or 3) .. '}') end
  if c.escopo ~= 'algumas' or type(c.curvasDaPista) ~= 'table' then return 26 end
  -- "algumas curvas": um botão por curva, aceso nas escolhidas
  local escolhidas = {}
  for _, n in ipairs(type(c.curvas) == 'table' and c.curvas or {}) do escolhidas[n] = true end
  local x2 = 20
  for _, n in ipairs(c.curvasDaPista) do
    local cl
    cl, x2 = eng.botao(x2, H - 42, tostring(n):sub(2, 3), escolhidas[n] == true)
    if cl then
      escolhidas[n] = not escolhidas[n]
      local lista = {}
      for _, m in ipairs(c.curvasDaPista) do
        if escolhidas[m] then lista[#lista + 1] = '"' .. m .. '"' end
      end
      eng.mudar('{"curvas":[' .. table.concat(lista, ',') .. ']}')
    end
  end
  return 46
end

-- "Abrir no app" (decisões de 26/11, item 6): a última volta do bloco no app do Windows.
eng.abrirNoApp = function(volta)
  eng.aviso, eng.avisoAte = 'pedindo ao app do Windows...', relogio() + 5
  pedirAoBackend(BACKEND .. '/api/radio/abrir-no-app', function(err, r)
    eng.avisoAte = relogio() + 8
    local ok, dados = false, nil
    if not err and r and r.status == 200 then ok, dados = pcall(JSON.parse, r.body) end
    eng.aviso = (ok and type(dados) == 'table' and dados.entregue) and 'aberto no app do Windows'
      or (r and r.status == 200 and 'o app do Windows está fechado' or 'o backend não respondeu ao pedido')
    log('engenheiro: abrir no app, volta ' .. tostring(volta) .. ': ' .. eng.aviso)
  end, '{"volta":' .. tostring(volta) .. '}')
end

-- A orientação, o delta ao vivo contra o alvo (a volta de delta) ou o "Abrir no app" (os boxes) e a lista do
-- debriefing: o retorno das curvas instruídas e todas as curvas acima do ruído, na ordem do tempo perdido.
eng.desenharODebriefing = function(db, d, W, fundo)
  local y = 30
  ui.dwriteDrawText(tostring(db.orientacao or 'Debriefing'), 16, vec2(20, y), CORES.vermelho)
  if db.repetida and db.pendente then ui.dwriteDrawText('orientação repetida', 11, vec2(W - 130, 10), CORES.apoio) end
  y = y + 24
  if db.tipo == 'box' then
    local clicou = eng.botao(20, y, 'Abrir no app · volta ' .. tostring(db.volta), false)
    if clicou and db.volta ~= nil then eng.abrirNoApp(db.volta) end
    if eng.aviso and relogio() < eng.avisoAte then ui.dwriteDrawText(eng.aviso, 11, vec2(200, y + 2), CORES.apoio) end
    y = y + 24
  else
    local dif = type(d.lenta) == 'table' and tonumber(d.lenta.difMelhorS) or nil
    local alvo = tonumber(d.alvoDoDeltaS) or 8
    local noAlvo = dif ~= nil and dif >= (tonumber(d.voltaLentaS) or 5)
    ui.dwriteDrawText('delta ' .. (dif and ((dif >= 0 and '+' or '−') .. decimal(math.abs(dif), 1) .. ' s') or '—')
      .. '  ·  alvo +' .. decimal(alvo, 1) .. ' s', 20, vec2(20, y), noAlvo and CORES.ganho or CORES.perda)
    y = y + 28
  end
  local itens = type(db.itens) == 'table' and db.itens or {}
  local largura = math.max(30, math.floor((W - 40) / 6.6))
  for k, it in ipairs(itens) do
    if y > fundo - 16 then
      ui.dwriteDrawText('+ ' .. tostring(#itens - k + 1) .. ' na lista do app', 11, vec2(20, y), CORES.fraco)
      break
    end
    ui.dwriteDrawText(corte(tostring(it.texto or it.trecho), largura), 13, vec2(20, y),
      it.tipo == 'retorno' and CORES.apoio or CORES.texto)
    y = y + 17
  end
  if #itens == 0 then ui.dwriteDrawText('nenhuma curva acima do ruído no bloco', 13, vec2(20, y), CORES.fraco) end
end

desenharOEngenheiro = function(dt)
  local t = relogio()
  eng.ultimoQuadro = t
  local W = ui.windowSize().x
  local H = ui.windowSize().y
  ui.drawRectFilled(vec2(0, 0), vec2(W, H), CORES.painel, 10)
  ui.drawRectFilled(vec2(0, 0), vec2(6, H), CORES.vermelho, 3)
  ui.dwriteDrawText('ENGENHEIRO', 13, vec2(20, 8), CORES.vermelho)
  local d = eng.dados
  if not d then
    caixa(estado.fora and 'sem backend' or 'lendo o engenheiro', 13, vec2(20, 30), vec2(W - 10, H - 10), CORES.fraco)
    return
  end
  if d.disponivel == false then
    caixa('Engenheiro: ' .. tostring(d.motivo or 'indisponível'), 13, vec2(20, 30), vec2(W - 10, H - 10), CORES.fraco)
    return
  end
  local pe = eng.desenharAsChaves(W, H)
  local fundo = H - pe - 4
  local L = tonumber(d.comprimentoM) or tonumber(mini.comprimento) or 0
  local okC, carro = pcall(ac.getCar, 0)
  local s = eng.s
  if not s and okC and carro then s = sDoCarro(carro) end
  local lenta, motivo = voltaLenta()
  local lista = type(d.lista) == 'table' and d.lista or {}
  local conf = d.ultimaConferencia
  local foco = oFoco()
  if d.desligado then
    caixa('Engenheiro desligado', 18, vec2(20, 30), vec2(W - 10, fundo), CORES.fraco)
    return
  end
  -- Decisões de 26/11, itens 6 e 7: a orientação (a volta de delta ou os boxes) e o debriefing, até ele ser dito;
  -- na volta lenta e nos boxes, a lista inteira.
  local db = type(d.debriefing) == 'table' and d.debriefing or nil
  if db and (db.pendente or lenta or estaNosBoxes()) then
    eng.desenharODebriefing(db, d, W, fundo)
    return
  end
  -- Depois da linha: a conferência do foco.
  if not lenta and type(conf) == 'table' and t - eng.conferenciaEm < ENGC.CONFERENCIA_S and conf.texto then
    local c = type(conf.conferidas) == 'table' and conf.conferidas[1] or {}
    caixa(tostring(conf.texto), 20, vec2(20, 30), vec2(W - 10, fundo - 20),
      c.aplicada == true and CORES.ganho or (c.aplicada == false and CORES.perda or CORES.texto))
    if foco then
      ui.dwriteDrawText('foco: ' .. tostring(foco.nome or foco.trecho) .. ' · ' .. tostring(foco.voltasEmFoco or 0) .. ' de '
        .. tostring(foco.voltasSemAplicar or 3) .. ' voltas', 12, vec2(20, fundo - 16), CORES.apoio)
    end
    return
  end
  if lenta then
    -- A volta lenta: a lista inteira, com a frase e a perda.
    ui.dwriteDrawText('volta lenta: ' .. tostring(motivo or ''), 12, vec2(120, 10), CORES.apoio)
    local y = 30
    for _, it in ipairs(lista) do
      if y > fundo - 16 then break end
      local perda = it.perdaS and ('−' .. decimal(math.abs(tonumber(it.perdaS)), 2) .. ' s') or ''
      local linha = tostring(it.janela or it.trecho) .. '  ' .. perda
      ui.dwriteDrawText(corte(linha, 80), 13, vec2(20, y), CORES.texto)
      y = y + 17
    end
    if #lista == 0 then ui.dwriteDrawText('nenhum trecho na lista', 13, vec2(20, y), CORES.fraco) end
    return
  end
  -- Sem foco: a janela nunca fica vazia sem explicação (emenda de 21/11, item 5).
  if not foco then
    caixa(tostring(d.esperando or 'Esperando uma volta que conte'), 18, vec2(20, 30), vec2(W - 10, fundo), CORES.apoio)
    return
  end
  -- A ficha da curva de foco, a volta toda, no texto do nível escolhido (decisões de 22/11, item 3).
  ui.dwriteDrawText('foco: ' .. tostring(foco.nome or foco.trecho) .. ' · ' .. tostring(foco.origem or ''), 12, vec2(120, 10), CORES.apoio)
  ui.drawRectFilled(vec2(14, 26), vec2(W - 10, fundo - 20), comAlfa(CORES.vermelho, 0.18), 6)
  caixa(tostring(foco.escritaDoNivel or foco.escrita or foco.trecho), 16, vec2(20, 30), vec2(W - 70, fundo - 24), CORES.texto)
  if s and L > 0 then
    local alvo = tonumber(foco.sFreada) or tonumber(foco.sPonto)
    if alvo then
      ui.dwriteDrawText('a ' .. decimal(aFrente(s, alvo, L), 0) .. ' m do ponto'
        .. (d.vozLiberada == false and ' · voz calada nesta volta' or ''), 12, vec2(20, fundo - 16), CORES.apoio)
    end
    if not MARCA_3D and okC and carro then
      local n = contagem321(foco, s, L, carro)
      if n then ui.dwriteDrawText(n, 44, vec2(W - 60, 30), CORES.vermelho) end
    end
  elseif not s then
    ui.dwriteDrawText('sem a posição do carro (o minimapa ainda não baixou a referência)', 12, vec2(20, fundo - 16), CORES.fraco)
  end
end

-- A marca no asfalto, no ponto de frenagem da curva de foco (ADR 0033, emenda de 21/11, item 13).
local function alturaDoAsfalto(marca, carro)
  local chave = tostring(marca.x) .. ':' .. tostring(marca.z)
  local h = eng.alturas[chave]
  if h then return h end
  local topo = (carro and carro.position.y or 0) + 30
  local ok, dist = pcall(physics.raycastTrack, vec3(marca.x, topo, marca.z), vec3(0, -1, 0), 200)
  if ok and tonumber(dist) and dist >= 0 then
    h = topo - dist
    eng.alturas[chave] = h
    return h
  end
  return nil
end

local function desenharAMarca()
  -- A marca acompanha a janela do engenheiro: desligada a janela na barra de apps, a marca some.
  if relogio() - eng.ultimoQuadro > ENGC.ABERTA_S then return end
  local d = eng.dados
  local foco = oFoco()
  if not d or d.disponivel == false or not eng.s or not foco then return end
  local marca, sp = foco.marca, tonumber(foco.sFreada)
  if type(marca) ~= 'table' or not marca.x or not marca.z or type(marca.direcao) ~= 'table' or not sp then return end
  local L = tonumber(d.comprimentoM) or 0
  local okC, carro = pcall(ac.getCar, 0)
  if not okC or not carro or L <= 0 then return end
  if aFrente(eng.s, sp, L) > ENGC.MARCA_ANTES_M and aFrente(sp, eng.s, L) > ENGC.MARCA_DEPOIS_M then return end
  local y = alturaDoAsfalto(marca, carro)
  if not y then return end
  local dx, dz = tonumber(marca.direcao[1]) or 0, tonumber(marca.direcao[2]) or 0
  local nx, nz = -dz, dx
  local a, b = ENGC.MARCA_COMPRIMENTO_M / 2, ENGC.MARCA_LARGURA_M / 2
  local yy = y + ENGC.MARCA_ALTURA_M
  render.quad(vec3(marca.x - dx * a - nx * b, yy, marca.z - dz * a - nz * b),
    vec3(marca.x - dx * a + nx * b, yy, marca.z - dz * a + nz * b),
    vec3(marca.x + dx * a + nx * b, yy, marca.z + dz * a + nz * b),
    vec3(marca.x + dx * a - nx * b, yy, marca.z + dz * a - nz * b), CORES.fantasma)
end

-- ── o custo no jogo: o FPS com os mapas ligados e desligados ────────────

local function novaContagem()
  return { soma = 0, n = 0, minimo = math.huge, maximo = 0, parado = 0,
           mini = { ligado = 0, desligado = 0 }, perto = { ligado = 0, desligado = 0 },
           rep = { ligado = 0, desligado = 0 }, eng = { ligado = 0, desligado = 0 } }
end
local fps = novaContagem()

local function situacao(c)
  if c.desligado == 0 then return 'ligado' end
  if c.ligado == 0 then return 'desligado' end
  return 'ligado e desligado'
end

local function amostrarOFps()
  local ok, sim = pcall(ac.getSim)
  if not ok or not sim then return end
  if sim.isPaused or sim.isReplayActive then
    fps.parado = fps.parado + 1
  else
    local v = tonumber(sim.fps) or 0
    fps.soma = fps.soma + v
    fps.n = fps.n + 1
    fps.minimo = math.min(fps.minimo, v)
    fps.maximo = math.max(fps.maximo, v)
    local agora = relogio()
    for nome, ultimo in pairs({ mini = mini.ultimoQuadro, perto = perto.ultimoQuadro, rep = rp.ultimoQuadro,
                                eng = eng.ultimoQuadro }) do
      local c = fps[nome]
      if agora - ultimo < 0.5 then c.ligado = c.ligado + 1 else c.desligado = c.desligado + 1 end
    end
  end
  if fps.n + fps.parado >= FPS_REGISTRO_S / FPS_AMOSTRA_S then
    if fps.n > 0 then
      log('fps: média ' .. decimal(fps.soma / fps.n, 1) .. ' (mín ' .. decimal(fps.minimo, 0) .. ', máx '
        .. decimal(fps.maximo, 0) .. ') em ' .. fps.n .. ' s; minimapa ' .. situacao(fps.mini)
        .. '; mapa aproximado ' .. situacao(fps.perto) .. '; replay ' .. situacao(fps.rep)
        .. '; engenheiro ' .. situacao(fps.eng) .. (MARCA_3D and ' (com a marca na pista)' or ' (com a contagem)'))
    end
    fps = novaContagem()
  end
end

-- ── as janelas fora da tela ─────────────────────────────────────────────

-- Teste de 24/10: o jogo trocou do monitor de 2.560 para o de 1.920 px, e o mapa aproximado abriu
-- na posição salva (x = 2.188), fora da tela. Uma janela assim nunca é desenhada, e o mouse não a
-- alcança. A cada 2 s, uma janela ligada do app com menos de 40 px dentro da tela volta para
-- dentro, encostada na borda mais perto. Uma janela que passa um pouco da borda fica onde está.
local MINIMO_NA_TELA = 40

local function trazerAsJanelasParaATela()
  if ac.getAppWindows == nil or ac.accessAppWindow == nil then return end
  local okU, estadoUi = pcall(ac.getUI)
  if not okU or not estadoUi or not estadoUi.windowSize then return end
  local tw, th = estadoUi.windowSize.x, estadoUi.windowSize.y
  local ok, janelas = pcall(ac.getAppWindows)
  if not ok or type(janelas) ~= 'table' then return end
  for _, j in ipairs(janelas) do
    if j.visible and type(j.title) == 'string' and j.title:find('Sistema de Telemetria e Otimização de Trajetórias', 1, true)
        and j.position and j.size then
      local p, s = j.position, j.size
      local dentroX = math.min(p.x + s.x, tw) - math.max(p.x, 0)
      local dentroY = math.min(p.y + s.y, th) - math.max(p.y, 0)
      if dentroX < MINIMO_NA_TELA or dentroY < MINIMO_NA_TELA then
        local okA, acesso = pcall(ac.accessAppWindow, j.name)
        if okA and acesso then
          local nx = math.min(math.max(p.x, 0), math.max(tw - s.x, 0))
          local ny = math.min(math.max(p.y, 0), math.max(th - s.y, 0))
          local okM = pcall(function() acesso:move(vec2(nx, ny)) end)
          log(j.title:match('^[^·]+'):gsub('%s+$', '') .. ': estava fora da tela, em ' .. decimal(p.x, 0) .. ' x '
            .. decimal(p.y, 0) .. ' (tela ' .. decimal(tw, 0) .. ' x ' .. decimal(th, 0) .. '); '
            .. (okM and ('trazida para ' .. decimal(nx, 0) .. ' x ' .. decimal(ny, 0)) or 'não consegui mover'))
        end
      end
    end
  end
end

-- ── ao abrir ────────────────────────────────────────────────────────────

if CALADO then
  log('a API do CSP não tem: ' .. table.concat(FALTA, ', ') .. '. O app fica calado.')
else
  log('ligado; pede as mensagens a ' .. BACKEND)
  if #FALTA_NO_MINIMAPA > 0 then
    log('minimapa desligado: a API do CSP não tem ' .. table.concat(FALTA_NO_MINIMAPA, ', '))
  elseif #FALTA_NO_APROXIMADO > 0 then
    log('mapa aproximado desligado: a API do CSP não tem ' .. table.concat(FALTA_NO_APROXIMADO, ', '))
  end
  if not PASTA_DA_VOZ then
    log('voz: sem o terceiro caminho (a pasta do app): ' .. (#FALTA_NA_PASTA > 0 and table.concat(FALTA_NA_PASTA, ', ') or 'sem a pasta'))
  end
  limparAVoz()
  lerOCaminhoGuardado()
  if voz.funciona then
    log('voz: começa pelo caminho que tocou da última vez: ' .. voz.funciona)
  end
  pcall(web.timeouts, 500, 500, 1000, 1500)
  -- O player é criado já ao abrir: na primeira vez, o CSP carrega o Media Foundation.
  oPlayer()
  pcall(function()
    ui.MediaPlayer.supportedAsync(function(suportado)
      log('voz: Media Foundation ' .. (suportado and 'disponível' or 'indisponível neste Windows'))
    end)
  end)
  setInterval(pedir, PERIODO_S)
  setInterval(function() pcall(trazerAsJanelasParaATela) end, 2)
  if MINIMAPA then
    lerAPistaDoApp()
    if APROXIMADO and not mini.imagem then
      log('mapa aproximado: sem a pista_detalhada.png na pasta do app; desenha só as bordas da pista')
    end
    setInterval(acompanharAVolta, 0.25)
    setInterval(gravarORastro, RASTRO_PERIODO_S)
    setInterval(amostrarOFps, FPS_AMOSTRA_S)
    setInterval(function() pcall(vigiarOsBoxes) end, 0.5)
    -- Pedido 52: a lista do engenheiro, a voz dos avisos e o bipe pelo s do carro (a cada quadro) e a marca.
    setInterval(lerOEngenheiro, ENGC.PERIODO_S)
    -- 03/12: protegido; o primeiro erro vai para o log (em 02/12, um erro aqui calou as falas e os bipes sem log)
    setInterval(function()
      local ok, erro = pcall(acompanharOsAvisos)
      if not ok and not eng.avisouErro then
        eng.avisouErro = true
        log('engenheiro: erro ao acompanhar as falas e os bipes: ' .. tostring(erro))
      end
    end, 0)
    if MARCA_3D then
      local okR = pcall(render.on, 'main.track.transparent', function()
        local ok, erro = pcall(desenharAMarca)
        if not ok and not eng.avisouFalta then
          log('engenheiro: a marca na pista falhou: ' .. tostring(erro))
          eng.avisouFalta = true
        end
      end)
      log('engenheiro: ' .. (okR and 'a marca na pista ligada (render.on)' or 'render.on recusou; a janela mostra a contagem'))
      if not okR then MARCA_3D = false end
    else
      log('engenheiro: a API do CSP não tem ' .. table.concat(FALTA_NA_MARCA, ', ') .. '; a janela mostra a contagem 3-2-1')
    end
  end
end
