# Fontes de dados — neuro3d-dados

Catálogo das bases usadas nos vídeos neuro 3D do @drluizcarlosbuchele, com licença, crédito para a legenda e situação. Conferido em 30/nov/2026.

Regra: o vídeo vai para um perfil de consultório particular, então trate o uso como **potencialmente comercial**. Use livremente CC0, PDDL e CC BY (com crédito). CC BY-SA exige que a obra derivada (o vídeo) seja compartilhada sob a mesma licença. Licenças NC (não comercial) só com autorização por escrito.

## Incorporadas neste repositório

| Pasta | Base | O que é | Licença | Crédito na legenda |
|---|---|---|---|---|
| `grade_0.5mm/`, `grade_1mm/`, `roi_0.25mm/`, `dti_0.8mm/`, `cortes/` | **Lüsebrink et al., Sci Data 2021** | Um voluntário saudável in vivo, 7T: T1 de 250 µm, T2, QSM, TOF de 150/250 µm, DTI. Inclui as nossas segmentações (cérebro, artérias, dura, núcleos). | CC0 | "RM 7T: Lüsebrink et al., Sci Data 2021 (CC0)" |
| `edlow_exvivo/` | **Edlow et al., Sci Data 2019** (OpenNeuro ds002179) | Cérebro ex vivo (doadora de 58 anos, sem doença neurológica), 7T, 100 µm. Aqui: cérebro inteiro em MNI a 0,5 mm e recortes de 0,2 mm (hipocampos, núcleos profundos, tronco e cerebelo). | CC0 | "RM 7T ex vivo: Edlow et al., Sci Data 2019 (OpenNeuro ds002179, CC0)" |
| `hcp1065_tratos/` | **Atlas de tractografia HCP-1065, Yeh 2022** (Nat Commun 13:4933) | 77 feixes de substância branca nomeados (piramidal, arqueado, radiação óptica, fórnice…), média de 1.065 adultos jovens, em MNI (ICBM 2009a). Até 2.500 fibras por feixe, reamostradas a 1 mm. | CC BY-SA 4.0 + agradecimento ao HCP | "Tratos: atlas HCP-1065 (Yeh, 2022; CC BY-SA 4.0), dados do Human Connectome Project" |
| `atag_7t/` | **ATAG 7T** (Keuken et al., NeuroImage 2014; Keuken et al., Brain Struct Funct 2017) | Mapas de probabilidade em MNI 0,5 mm de estriado, GPi, GPe, núcleo rubro, substância negra, núcleo subtalâmico e substância cinzenta periaquedutal, em adultos jovens, de meia-idade e idosos. | CC BY 3.0 | "Atlas ATAG 7T: Keuken et al. (CC BY)" |
| `allen_3d_2020/` | **Allen Human Reference Atlas – 3D, 2020** (Ding et al.) | Parcelamento em 141 estruturas, desenhado no ICBM 2009b (MNI), mais a ontologia com nomes e cores. | CC BY 4.0 (desde set/2022) | "Atlas: Allen Human Reference Atlas – 3D, 2020 (Allen Institute, CC BY 4.0)" |
| (skill `dados-bigbrain`) | **BigBrain** (Amunts et al., Science 2013) | Histologia 3D de 20 µm. | CC BY-NC-SA 4.0 | Pedido de autorização enviado em 26/nov/2026; usar só com resposta |

Observação sobre espaços: Lüsebrink está no espaço do próprio voluntário (RAS, mm). Edlow, HCP-1065, ATAG e Allen estão em MNI. Para combinar com o cérebro Lüsebrink é preciso registrar (afim ou não linear); diga no vídeo que estruturas de atlas são "média de muitas pessoas, ajustada".

## Verificadas e não incorporadas (por quê)

| Base | Situação |
|---|---|
| **StudyForrest 7T** (OpenNeuro ds000113, PDDL) | Livre e acessível. Tem TOF 7T de cerca de 0,3 mm em 20 pessoas, inferior ao TOF de 150/250 µm do Lüsebrink. Baixar só se um vídeo precisar mostrar variação anatômica entre pessoas. |
| **CEREBRUM-7T / Glasgow** (OpenNeuro ds003642) | Licença **CC0** (não CC BY), autores **Svanera e Muckli** (não Bontempi). MP2RAGE de 0,63 mm em dezenas de voluntários, com segmentações automáticas. Resolução menor que a nossa; útil só para variação entre pessoas. |
| **Bollmann et al., eLife 2022** (OSF nr6gc) | TOF 7T de 140–160 µm das artérias piais, o detalhe vascular mais fino in vivo. O repositório do OSF **não declara licença** (o artigo é CC BY, os dados não). Pedir autorização aos autores antes de usar. Ótimo candidato para AVC. |
| **Human Connectome Project 7T (dados brutos)** | Exige conta no ConnectomeDB e aceite dos termos (Open Access Data Use Terms), feito pelo médico. O atlas HCP-1065 já cobre os tratos. |
| **OASIS-3 / OASIS-4** | Únicas bases da lista com **doença real** (atrofia na doença de Alzheimer, PET amiloide e tau). Exigem cadastro e aprovação; proíbem reconstrução de rosto e redistribuição fora dos termos. Não podem ir para este repositório. |
| **ADNI** | Exige solicitação aprovada; política de publicação desenhada para artigos científicos. Não recomendado para Instagram. |
| **Allen Human Brain Atlas (expressão gênica, histologia)** | Termos de uso restringem uso comercial sem autorização escrita. Use só o Allen 3D 2020 (CC BY). |
| **OpenMind (MIC-DKFZ, Hugging Face)** | CC BY 4.0, mas é uma coletânea de 114 mil volumes do OpenNeuro para treinar IA, sem anatomia nova para nós. |
| **NITRC** | Portal, não base; o ATAG veio de lá. |
| **NIH 3D** | Licença por modelo (cada autor escolhe). Baixar caso a caso, conferindo a licença de cada modelo. |
| **Embodi3D** | Comunitário, licenças pouco claras. Evitar. |
| **BrainWeb** | Cérebro **simulado** (fantoma), não anatomia real. Contraria a regra de anatomia real dos vídeos. |
| **3D Slicer Sample Data** | Dados de teste de software; sem ganho sobre as bases acima. |

## Texto de crédito e transparência para a legenda

No vídeo, a nota curta (ex.: "Cérebro real de voluntário saudável (RM 7 Tesla, Lüsebrink et al., 2021). Hematoma e cirurgia simulados."). Na legenda do Instagram, ao final:

> Imagens: reconstrução 3D a partir de dados reais de pesquisa em ressonância de 7 Tesla [créditos da tabela]. Lesões e procedimentos são simulações educativas. Exames de pesquisa em 7 Tesla não substituem os exames clínicos (1,5 ou 3 Tesla) nem a avaliação médica individual.
