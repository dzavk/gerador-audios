# Exemplos de Prompts para Gerador IA

Este arquivo contém exemplos de prompts que você pode usar com o `gerador_ia.py`.

## 1. Criar Histórias

### História Infantil
```bash
python gerador_ia.py -p "Escreva uma história infantil curta sobre um dragão que tem medo de fogo. A história deve ter início, meio e fim, e ensinar sobre coragem." -o historia_dragao.mp3 -v giuliaF
```

### Conto de Ficção Científica
```bash
python gerador_ia.py -p "Crie um conto de ficção científica de 5 minutos sobre o primeiro contato com alienígenas." -o ficcao_cientifica.mp3
```

## 2. Conteúdo Educacional

### Explicar Conceitos
```bash
python gerador_ia.py -p "Explique o que é inteligência artificial de forma simples e didática, como se estivesse falando para uma criança de 10 anos. Use exemplos do dia a dia." -o explicacao_ia.mp3 -v franciscaF
```

### Resumo de Tópico
```bash
python gerador_ia.py -p "Crie um resumo educativo sobre a fotossíntese, explicando o processo de forma clara e objetiva em 3 parágrafos." -o fotossintese.mp3
```

## 3. Processar Textos Existentes

### Resumir Artigo
```bash
python gerador_ia.py -f artigo_longo.txt -i "Resuma este artigo em 3 parágrafos principais, mantendo as informações mais importantes." -o resumo_artigo.mp3
```

### Simplificar Texto Técnico
```bash
python gerador_ia.py -f documento_tecnico.txt -i "Simplifique este texto técnico para linguagem leiga, mantendo as informações essenciais." -o texto_simples.mp3
```

### Traduzir Texto
```bash
python gerador_ia.py -f texto_ingles.txt -i "Traduza este texto para português brasileiro de forma natural e fluente." -o texto_traduzido.mp3
```

## 4. Conteúdo para Podcast/Vídeo

### Roteiro de Podcast
```bash
python gerador_ia.py -p "Crie um roteiro de podcast de 5 minutos sobre as tendências de tecnologia em 2026. Inclua introdução, 3 tópicos principais e conclusão." -o roteiro_podcast.mp3 -v antonioM
```

### Script de Vídeo Educativo
```bash
python gerador_ia.py -p "Escreva um script para vídeo educativo de 3 minutos sobre como funciona a internet. Use linguagem acessível e exemplos práticos." -o script_video.mp3
```

## 5. Notícias e Informações

### Resumo de Notícias
```bash
python gerador_ia.py -p "Crie um boletim de notícias resumido sobre os principais avanços em IA nas últimas semanas." -o noticias_ia.mp3 -v franciscaF -s +10%
```

### Análise de Tema
```bash
python gerador_ia.py -p "Analise os impactos positivos e negativos da automação no mercado de trabalho. Apresente uma visão equilibrada em 4 parágrafos." -o analise_automacao.mp3
```

## 6. Conteúdo Criativo

### Poesia
```bash
python gerador_ia.py -p "Escreva um poema sobre o mar e suas ondas, com 4 estrofes." -o poema_mar.mp3 -v giuliaF -s -10%
```

### Meditação Guiada
```bash
python gerador_ia.py -p "Crie um script de meditação guiada de 5 minutos focada em respiração e relaxamento." -o meditacao.mp3 -v raquelF -s -15%
```

## 7. Uso com System Prompt

### Estilo Específico
```bash
python gerador_ia.py -p "Explique o que é blockchain" -o blockchain.mp3 --system "Você é um professor universitário que explica conceitos complexos de forma clara e estruturada."
```

### Tom Personalizado
```bash
python gerador_ia.py -p "Fale sobre inteligência artificial" -o ia_descontraida.mp3 --system "Você é um comunicador descontraído que usa humor e exemplos do cotidiano para explicar tecnologia."
```

## 8. Ajustes de Voz

### Voz Mais Lenta (ideal para aprendizado)
```bash
python gerador_ia.py -p "Explique passo a passo como fazer café" -o tutorial_cafe.mp3 -s -20%
```

### Voz Mais Rápida (ideal para resumos)
```bash
python gerador_ia.py -p "Resuma as principais tecnologias de 2025" -o resumo_tech.mp3 -s +25%
```

### Voz Mais Grave
```bash
python gerador_ia.py -p "Narre uma história de suspense" -o suspense.mp3 -v antonioM -p2 -10Hz
```

## 9. Controle de Tokens

### Texto Curto
```bash
python gerador_ia.py -p "Explique IA em um parágrafo" -o ia_curto.mp3 --max-tokens 500
```

### Texto Longo
```bash
python gerador_ia.py -p "Escreva um ensaio completo sobre o futuro da tecnologia" -o ensaio_tech.mp3 --max-tokens 8000
```

## 10. Temperatura (Criatividade)

### Mais Criativo
```bash
python gerador_ia.py -p "Invente uma história surreal" -o historia_criativa.mp3 --temperatura 1.5
```

### Mais Focado/Preciso
```bash
python gerador_ia.py -p "Explique o teorema de Pitágoras" -o pitagoras.mp3 --temperatura 0.3
```

## Dicas

1. **Para conteúdo educacional**: Use vozes claras (antonioM, franciscaF) com velocidade normal ou -10%
2. **Para histórias**: Use giuliaF ou franciscaF com variações de pitch
3. **Para podcast profissional**: Use antonioM com +5% de velocidade
4. **Para meditação/relaxamento**: Use -20% velocidade e -5Hz de pitch
5. **Sempre salve o texto**: O gerador salva automaticamente o texto gerado em .txt para referência
