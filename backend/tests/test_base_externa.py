"""Pedido 53: a leitura da base Assetto Corsa Gym, sem rede e sem a base."""

from __future__ import annotations

import os
import pickle
import struct

import numpy as np
import pytest

from ml.modelo2 import base_externa as be


def test_o_pickle_so_abre_com_as_classes_do_numpy(tmp_path):
    ok = tmp_path / "ok.pkl"
    ok.write_bytes(pickle.dumps({"states": [{"speed": np.float64(1.5), "sensors": np.arange(3.0)}], "static_info": ""}))
    data = be.ler_pkl(ok)
    assert data["states"][0]["sensors"].tolist() == [0.0, 1.0, 2.0]

    class Perigo:
        def __reduce__(self):
            return (os.getcwd, ())

    bad = tmp_path / "bad.pkl"
    bad.write_bytes(pickle.dumps({"x": Perigo()}))
    with pytest.raises(pickle.UnpicklingError, match="nao permitida"):
        be.ler_pkl(bad)


def _ld(path, channels):
    """Um `.ld` minimo com os canais dados (float32), no layout que o leitor espera."""
    head_size = struct.calcsize(be._CABECALHO)
    chan_size = struct.calcsize(be._CANAL)
    meta0 = head_size
    data0 = meta0 + chan_size * len(channels)
    blobs, metas, offset = [], [], data0
    for i, (name, unit, values) in enumerate(channels):
        arr = np.asarray(values, dtype=np.float32)
        nxt = meta0 + chan_size * (i + 1) if i + 1 < len(channels) else 0
        metas.append(struct.pack(be._CANAL, 0, nxt, offset, arr.size, 0, 0x07, 4, 100, 0, 1, 1, 0,
                                 name.encode(), b"", unit.encode()))
        blobs.append(arr.tobytes())
        offset += arr.nbytes
    head = bytearray(head_size)
    struct.pack_into("<I4xII", head, 0, 0x40, meta0, data0)
    path.write_bytes(bytes(head) + b"".join(metas) + b"".join(blobs))


def test_o_leitor_do_ld_le_os_canais_e_as_voltas_completas(tmp_path):
    f = tmp_path / "x.ld"
    count = [1] * 10 + [2] * 10 + [3] * 10 + [4] * 5
    last = [0.0] * 10 + [90.0] * 10 + [88.5] * 10 + [87.25] * 5
    _ld(f, [("Throttle Pos", "%", np.linspace(0, 100, 35)), ("Session Lap Count", "", count),
            ("Last Lap Time", "s", last)])
    c = be.canais_ld(f)
    assert set(c) == {"Throttle Pos", "Session Lap Count", "Last Lap Time"}
    assert c["Throttle Pos"]["unidade"] == "%" and c["Throttle Pos"]["freq"] == 100
    assert c["Throttle Pos"]["valores"][-1] == pytest.approx(100.0)
    # duas voltas inteiras: da 2 (tempo 88,5 no Last Lap Time da troca seguinte) e da 3 (87,25)
    assert be.voltas_completas(c) == [(10, 20, 88.5), (20, 30, 87.25)]


def test_os_arquivos_humanos_e_o_codigo_do_piloto():
    assert be.humano("data_sets/monza/dallara_f317/20240229_HC/laps/a.pkl")
    assert not be.humano("data_sets/monza/dallara_f317/20240328_SAC_10M/laps/a.pkl")
    assert not be.humano("data_sets/indi/20240619_AyR/laps/a.ld")
    assert be.codigo_do_piloto("20240410_A_12_123") == "A_12_123"
    assert be.codigo_do_piloto("20240215_154341_HC") == "HC"
