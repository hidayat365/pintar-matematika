"""Paket pembangkit soal untuk semua mata pelajaran di Bintang Kelas."""

from . import inggris, ipas, matematika, pancasila, sunda, umum
from .umum import JUMLAH_SOAL

__all__ = ["JUMLAH_SOAL", "umum", "matematika", "inggris", "ipas", "pancasila", "sunda"]
