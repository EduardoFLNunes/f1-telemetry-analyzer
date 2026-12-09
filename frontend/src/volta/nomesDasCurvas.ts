/**
 * Os nomes oficiais das curvas (ADR 0033, decisões de 02/12 à tarde, itens 4 a 6): o padrão em tudo o que o piloto
 * lê. Vêm do backend (`/api/curvas/nomes`), que lê `data/pistas/<pista>/nomes_das_curvas.json`; com a chave
 * `nomesDasCurvas` em "numeros", ou sem nome no arquivo, a curva aparece como "Curva 4" (e "4" no mapa).
 */
import { useEffect, useState } from 'react';
import { api } from '../api/client';

type Nome = { escrito: string; falado: string; mapa: string };
let nomes: Record<string, Nome> = {};
let pedido: Promise<void> | null = null;
const ouvintes = new Set<() => void>();

function codigoDe(curva: string | null | undefined): string {
  return String(curva ?? '').slice(0, 3);
}

function numeroDe(curva: string | null | undefined): number | null {
  const c = codigoDe(curva);
  return /^C\d\d$/.test(c) ? parseInt(c.slice(1), 10) : null;
}

/** Como o piloto lê a curva: "Descida do Lago" (ou "Curva 4"). */
export function nomeDaCurva(curva: string | null | undefined): string {
  const n = nomes[codigoDe(curva)];
  if (n) return n.escrito;
  const k = numeroDe(curva);
  return k !== null ? `Curva ${k}` : String(curva ?? '');
}

/** O rótulo do mapa da pista inteira: o nome (ou o número, "4"). */
export function rotuloNoMapa(curva: string | null | undefined): string {
  const n = nomes[codigoDe(curva)];
  if (n) return n.mapa;
  const k = numeroDe(curva);
  return k !== null ? String(k) : String(curva ?? '');
}

export function lerOsNomes(): Promise<void> {
  if (!pedido) {
    pedido = api
      .getNomesDasCurvas()
      .then((r: any) => {
        nomes = r && typeof r.curvas === 'object' ? r.curvas : {};
        ouvintes.forEach((f) => f());
      })
      .catch(() => {
        pedido = null;
      });
  }
  return pedido;
}

/** Faz o componente desenhar de novo quando os nomes chegam. */
export function useNomesDasCurvas(): number {
  const [versao, setVersao] = useState(0);
  useEffect(() => {
    const ouvir = () => setVersao((v) => v + 1);
    ouvintes.add(ouvir);
    lerOsNomes();
    return () => {
      ouvintes.delete(ouvir);
    };
  }, []);
  return versao;
}

/** Só para os testes. */
export function definirOsNomes(n: Record<string, Nome>): void {
  nomes = n;
}

export type Caixa = { x: number; y: number; w: number; h: number };

/**
 * ADR 0033, decisões de 02/12 à tarde, item 6: o rótulo de cada curva para fora dela, com uma seta curta até o ápice.
 * O rótulo é afastado em passos até não cobrir a pista nem outro rótulo e caber no quadro.
 */
export function posicionarRotulos(
  rotulos: Array<{ id: string; texto: string; apice: [number, number]; fora: [number, number] }>,
  pista: Array<[number, number]>,
  largura: number,
  altura: number,
  tamanhoDaLetra = 12,
): Array<{ id: string; texto: string; caixa: Caixa; seta: [number, number, number, number] }> {
  const caixas: Caixa[] = [];
  const out: Array<{ id: string; texto: string; caixa: Caixa; seta: [number, number, number, number] }> = [];
  for (const r of rotulos) {
    const n = Math.hypot(r.fora[0], r.fora[1]) || 1;
    const fx = r.fora[0] / n;
    const fy = r.fora[1] / n;
    const w = r.texto.length * tamanhoDaLetra * 0.56 + 6;
    const h = tamanhoDaLetra + 4;
    let melhor: { custo: number; caixa: Caixa; ponta: [number, number]; dx: number; dy: number } | null = null;
    // para fora primeiro; depois, girando para os dois lados; o primeiro lugar livre fica, senao o de menor custo
    busca: for (const graus of [0, 25, -25, 50, -50, 75, -75, 105, -105]) {
      const a = (graus * Math.PI) / 180;
      const dx = fx * Math.cos(a) - fy * Math.sin(a);
      const dy = fx * Math.sin(a) + fy * Math.cos(a);
      for (let passo = 0; passo <= 14; passo += 1) {
        const d = 14 + passo * 7;
        const cx = r.apice[0] + dx * d;
        const cy = r.apice[1] + dy * d;
        const x = dx < -0.3 ? cx - w : dx > 0.3 ? cx : cx - w / 2;
        const y = dy < -0.3 ? cy - h : dy > 0.3 ? cy : cy - h / 2;
        const fora = x < 2 || y < 2 || x + w > largura - 2 || y + h > altura - 2;
        const rotulosCobertos = caixas.filter((b) => x < b.x + b.w && x + w > b.x && y < b.y + b.h && y + h > b.y).length;
        const pistaCoberta = pista.filter(([px, py]) => px > x - 4 && px < x + w + 4 && py > y - 4 && py < y + h + 4).length;
        const base = passo * 0.5 + Math.abs(graus) / 25;
        const custo = (fora ? 1e6 : 0) + rotulosCobertos * 1000 + pistaCoberta * 20 + base;
        if (!melhor || custo < melhor.custo) melhor = { custo, caixa: { x, y, w, h }, ponta: [cx, cy], dx, dy };
        if (custo === base) break busca;
      }
    }
    if (!melhor) continue;
    caixas.push(melhor.caixa);
    const { dx, dy, ponta } = melhor;
    out.push({ id: r.id, texto: r.texto, caixa: melhor.caixa, seta: [ponta[0] - dx * 2, ponta[1] - dy * 2, r.apice[0] + dx * 5, r.apice[1] + dy * 5] });
  }
  return out;
}
