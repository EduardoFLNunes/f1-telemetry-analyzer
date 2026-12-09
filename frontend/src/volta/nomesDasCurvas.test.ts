import { describe, expect, it } from 'vitest';
import { definirOsNomes, nomeDaCurva, posicionarRotulos, rotuloNoMapa } from './nomesDasCurvas';

describe('os nomes das curvas (ADR 0033, decisões de 02/12 à tarde)', () => {
  it('usa o nome oficial e, sem ele, o número', () => {
    definirOsNomes({ C04: { escrito: 'Descida do Lago', falado: 'Descida do Lago', mapa: 'Descida do Lago' } });
    expect(nomeDaCurva('C04')).toBe('Descida do Lago');
    expect(nomeDaCurva('C04-esq.')).toBe('Descida do Lago');
    expect(nomeDaCurva('C07')).toBe('Curva 7');
    expect(rotuloNoMapa('C07')).toBe('7');
  });

  it('põe o rótulo para fora, sem cobrir a pista nem outro rótulo, dentro do quadro', () => {
    // uma pista reta na horizontal em y = 100 e duas curvas com o ápice no mesmo ponto
    const pista: Array<[number, number]> = Array.from({ length: 60 }, (_, i) => [i * 10, 100]);
    const r = posicionarRotulos(
      [
        { id: 'C01', texto: 'S do Senna', apice: [300, 100], fora: [0, -1] },
        { id: 'C02', texto: 'Curva do Sol', apice: [300, 100], fora: [0, -1] },
      ],
      pista,
      640,
      420,
    );
    expect(r).toHaveLength(2);
    for (const { caixa } of r) {
      expect(caixa.y + caixa.h).toBeLessThan(96); // acima da pista
      expect(caixa.y).toBeGreaterThan(0);
    }
    const [a, b] = r.map((x) => x.caixa);
    const cobre = a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
    expect(cobre).toBe(false);
    // a seta vai do rótulo até perto do ápice
    expect(Math.hypot(r[0].seta[2] - 300, r[0].seta[3] - 100)).toBeLessThan(6);
  });
});
