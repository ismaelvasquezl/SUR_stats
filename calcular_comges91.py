#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cálculo del COMGES 9.1 (criterio de pertinencia) para
SAPU Tongoy + Posta de Salud Rural Guanaqueros.

Indicador NO vigente en la norma COMGES 2026; se calcula como gestión
interna del establecimiento, con el criterio histórico (2021-2024).

FLUJO (importante):
  La pertinencia de la atención efectiva es CASO A CASO y NO se puede
  automatizar del todo (una misma prestación puede ser pertinente o no según
  el diagnóstico). Por eso el flujo es:
    1) El equipo DEPURA el reporte: deja en blanco / descarta la cita de
       seguimiento cuando NO es atingente al diagnóstico (ver
       'criterios_pertinencia.json' como guía).
    2) Este script calcula el indicador sobre el archivo YA DEPURADO:
       atención efectiva = cita en estado 'VISITADO'.
    3) Además hace un PRE-CHEQUEO QA: lista las prestaciones "a revisar"
       que hayan quedado como efectivas, para verificar la depuración.
       (No cambia el conteo; es solo control de calidad.)

Uso:
    python3 calcular_comges91.py  RUTA_DEL_REPORTE_DEPURADO.csv
Requiere: pandas   (pip install pandas)
Lee 'criterios_pertinencia.json' desde la misma carpeta.
"""
import sys, json, re
from math import sqrt
import pandas as pd

ESTAB = ['SAPU TONGOY', 'POSTA DE SALUD RURAL GUANAQUEROS']
GRUPOS = [('HTA', r'^I1[0-5]'), ('Diabetes', r'^E1[0-4]'), ('Asma/EPOC', r'^J4[0-7]')]


def leer_csv(ruta):
    for enc in ('utf-8-sig', 'cp1252', 'latin-1'):
        try:
            df = pd.read_csv(ruta, sep=';', encoding=enc, dtype=str, keep_default_na=False)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise SystemExit('No pude decodificar el archivo (probé utf-8/cp1252/latin-1).')
    df.columns = [c.strip() for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()
    return df


def wilson(k, n):
    if n == 0:
        return (float('nan'), float('nan'), float('nan'))
    p = k/n; d = 1 + 1.96**2/n
    c = (p + 1.96**2/(2*n))/d
    h = 1.96*sqrt(p*(1-p)/n + 1.96**2/(4*n*n))/d
    return (100*p, 100*(c-h), 100*(c+h))


def grupo_de(cie):
    c = cie.upper().replace('.', '')
    for nombre, patron in GRUPOS:
        if re.match(patron, c):
            return nombre
    return None


def main():
    if len(sys.argv) < 2:
        raise SystemExit('Uso: python3 calcular_comges91.py RUTA_DEL_REPORTE_DEPURADO.csv')
    df = leer_csv(sys.argv[1])
    try:
        R = json.load(open('criterios_pertinencia.json', encoding='utf-8'))
    except FileNotFoundError:
        R = {}
    revisar = set(x.upper() for x in R.get('revisar_siempre_en_ENT', []))

    df = df[df['Establecimiento de Atención'].str.upper().isin([e.upper() for e in ESTAB])].copy()
    if df.empty:
        raise SystemExit('No hay atenciones de Tongoy/Guanaqueros en el archivo.')
    df['grupo'] = df['Código CIE-10 Egreso'].map(grupo_de)
    ent = df[df['grupo'].notna()].copy()
    ent['efectiva'] = ent['Estado Cita'].str.upper() == 'VISITADO'
    ent['derivado'] = ent['Estado Cita'].str.strip() != ''
    ent['fecha'] = pd.to_datetime(ent['Fecha Atencion'], format='%d-%m-%Y', errors='coerce')
    ent['mes'] = ent['fecha'].dt.strftime('%Y-%m')

    n = len(ent); k = int(ent['efectiva'].sum()); der = int(ent['derivado'].sum())
    p, lo, hi = wilson(k, n)
    print('=' * 60)
    print('COMGES 9.1 (criterio pertinente) — Tongoy–Guanaqueros')
    print('=' * 60)
    print(f'Atenciones ENT (denominador)   : {n}')
    print(f'Derivación pertinente (cita)   : {der}')
    print(f'Atención efectiva (VISITADO)   : {k}')
    print(f'COMGES 9.1                     : {p:.1f}%   (IC95% {lo:.1f}–{hi:.1f})')
    print('-' * 60)
    print('Por patología (efectiva/ENT):')
    for g, _ in GRUPOS:
        s = ent[ent['grupo'] == g]
        if len(s):
            print(f'   {g:12s}: {int(s["efectiva"].sum())}/{len(s)} = {100*s["efectiva"].mean():.1f}%')
    print('-' * 60)
    print('Mensual (efectiva/ENT = %):')
    for m, s in ent.groupby('mes'):
        print(f'   {m}: {int(s["efectiva"].sum())}/{len(s)} = {100*s["efectiva"].mean():4.1f}%')

    # Pre-chequeo QA: prestaciones "a revisar" que quedaron como efectivas
    if revisar:
        flag = ent[ent['efectiva'] & ent['Cita'].str.upper().isin(revisar)]
        print('-' * 60)
        if len(flag):
            print('⚠ QA — efectivas con prestación "a revisar" (confirmar que fueron pertinentes):')
            for p2, c in flag['Cita'].value_counts().items():
                print(f'   • {p2}  (×{c})')
        else:
            print('QA: ninguna efectiva quedó con prestación de la lista "a revisar". OK.')
    print('=' * 60)


if __name__ == '__main__':
    main()
