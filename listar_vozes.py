#!/usr/bin/env python3
"""
Script para listar todas as vozes disponíveis no Edge TTS
"""
import asyncio
import edge_tts


async def listar_todas_vozes():
    """Lista todas as vozes disponíveis no Edge TTS"""
    print("\n" + "="*80)
    print("TODAS AS VOZES DISPONÍVEIS NO EDGE TTS")
    print("="*80 + "\n")

    voices = await edge_tts.list_voices()

    # Filtrar vozes em português
    vozes_pt = [v for v in voices if v['Locale'].startswith('pt-')]

    # Agrupar por idioma
    vozes_pt_br = [v for v in vozes_pt if v['Locale'].startswith('pt-BR')]
    vozes_pt_pt = [v for v in vozes_pt if v['Locale'].startswith('pt-PT')]

    # Exibir vozes do Brasil
    print("╔═══ PORTUGUÊS DO BRASIL (pt-BR) ═══╗\n")
    for voz in sorted(vozes_pt_br, key=lambda x: x['ShortName']):
        genero = voz['Gender']
        nome = voz['ShortName']
        nome_friendly = voz['FriendlyName']
        print(f"  📢 {nome}")
        print(f"     Nome: {nome_friendly}")
        print(f"     Gênero: {genero}")
        print()

    # Exibir vozes de Portugal
    print("\n╔═══ PORTUGUÊS DE PORTUGAL (pt-PT) ═══╗\n")
    for voz in sorted(vozes_pt_pt, key=lambda x: x['ShortName']):
        genero = voz['Gender']
        nome = voz['ShortName']
        nome_friendly = voz['FriendlyName']
        print(f"  📢 {nome}")
        print(f"     Nome: {nome_friendly}")
        print(f"     Gênero: {genero}")
        print()

    print("="*80)
    print(f"Total de vozes em português: {len(vozes_pt)}")
    print(f"  • Brasil: {len(vozes_pt_br)}")
    print(f"  • Portugal: {len(vozes_pt_pt)}")
    print("="*80 + "\n")


if __name__ == '__main__':
    asyncio.run(listar_todas_vozes())
