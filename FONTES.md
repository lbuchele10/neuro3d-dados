# Fontes de dados — neuro3d-dados

Catálogo das bases usadas nos vídeos neuro 3D do @drluizcarlosbuchele, com licença, crédito para a legenda e situação. Conferido em 30/nov/2026.

Regra: o Instagram @drluizcarlosbuchele é **educativo e não comercial** (nada é vendido, não há monetização nem publicidade). Por isso valem CC0, PDDL, CC BY e também licenças NC (não comercial), sempre com crédito. Licenças SA (compartilha igual) exigem que o vídeo seja declarado sob a mesma licença. Se algum dia o uso passar a ser comercial (venda de curso, patrocínio), reveja as bases NC.

## Incorporadas neste repositório

| Pasta | Base | O que é | Licença | Crédito na legenda |
|---|---|---|---|---|
| `grade_0.5mm/`, `grade_1mm/`, `roi_0.25mm/`, `dti_0.8mm/`, `cortes/` | **Lüsebrink et al., Sci Data 2021** | Um voluntário saudável in vivo, 7T: T1 de 250 µm, T2, QSM, TOF de 150/250 µm, DTI. Inclui as nossas segmentações (cérebro, artérias, dura, núcleos). | CC0 | "RM 7T: Lüsebrink et al., Sci Data 2021 (CC0)" |
| `edlow_exvivo/` | **Edlow et al., Sci Data 2019** (OpenNeuro ds002179) | Cérebro ex vivo (doadora de 58 anos, sem doença neurológica), 7T, 100 µm. Aqui: cérebro inteiro em MNI a 0,5 mm e recortes de 0,2 mm (hipocampos, núcleos profundos, tronco e cerebelo). | CC0 | "RM 7T ex vivo: Edlow et al., Sci Data 2019 (OpenNeuro ds002179, CC0)" |
| `hcp1065_tratos/` | **Atlas de tractografia HCP-1065, Yeh 2022** (Nat Commun 13:4933) | 77 feixes de substância branca nomeados (piramidal, arqueado, radiação óptica, fórnice…), média de 1.065 adultos jovens, em MNI (ICBM 2009a). Até 2.500 fibras por feixe, reamostradas a 1 mm. | CC BY-SA 4.0 + agradecimento ao HCP | "Tratos: atlas HCP-1065 (Yeh, 2022; CC BY-SA 4.0), dados do Human Connectome Project" |
| `atag_7t/` | **ATAG 7T** (Keuken et al., NeuroImage 2014; Keuken et al., Brain Struct Funct 2017) | Mapas de probabilidade em MNI 0,5 mm de estriado, GPi, GPe, núcleo rubro, substância negra, núcleo subtalâmico e substância cinzenta periaquedutal, em adultos jovens, de meia-idade e idosos. | CC BY 3.0 | "Atlas ATAG 7T: Keuken et al. (CC BY)" |
| `allen_3d_2020/` | **Allen Human Reference Atlas – 3D, 2020** (Ding et al.) | Parcelamento em 141 estruturas, desenhado no ICBM 2009b (MNI), mais a ontologia com nomes e cores. | CC BY 4.0 (desde set/2022) | "Atlas: Allen Human Reference Atlas – 3D, 2020 (Allen Institute, CC BY 4.0)" |
| `bollmann_tof140/` | **Bollmann et al., eLife 2022** (OSF nr6gc, sujeito 2) | Angiografia TOF 7T de 140 µm in vivo: lâmina axial de ~2 cm da convexidade com as artérias piais e pericalosas, mais as segmentações de artérias e veias feitas pelos autores. É o detalhe vascular mais fino in vivo disponível. Espaço próprio do sujeito. | O repositório OSF não declara licença; artigo CC BY 4.0. Uso educativo com crédito autorizado pelo médico em 30/nov/2026 | "Angiografia 7T de 140 µm: Bollmann et al., eLife 2022" |
| (skill `dados-bigbrain`) | **BigBrain** (Amunts et al., Science 2013) | Histologia 3D de 20 µm. | CC BY-NC-SA 4.0: o uso não comercial é permitido pela licença; o vídeo fica sob CC BY-NC-SA | "Histologia: BigBrain, Amunts et al., Science 2013 (CC BY-NC-SA 4.0)" |

Observação sobre espaços: Lüsebrink e Bollmann estão cada um no espaço do próprio voluntário (RAS, mm). Edlow, HCP-1065, ATAG e Allen estão em MNI. Para combinar com o cérebro Lüsebrink é preciso registrar (afim ou não linear); diga no vídeo que estruturas de atlas são "média de muitas pessoas, ajustada".

## Verificadas e não incorporadas (por quê)

| Base | Situação |
|---|---|
| **StudyForrest 7T** (OpenNeuro ds000113, PDDL) | Livre e acessível. Tem TOF 7T de cerca de 0,3 mm em 20 pessoas, inferior ao TOF de 150/250 µm do Lüsebrink. Baixar só se um vídeo precisar mostrar variação anatômica entre pessoas. |
| **CEREBRUM-7T / Glasgow** (OpenNeuro ds003642) | Licença **CC0** (não CC BY), autores **Svanera e Muckli** (não Bontempi). MP2RAGE de 0,63 mm em dezenas de voluntários, com segmentações automáticas. Resolução menor que a nossa; útil só para variação entre pessoas. |
| **Bollmann et al., sujeitos 1 e 3** (OSF nr6gc) | Lâminas finas de 160 µm (cerca de 7 mm cada). Incorporado só o sujeito 2, de 140 µm, que cobre mais território. Baixar os outros se um vídeo precisar. |
| **Human Connectome Project 7T (dados brutos)** | Exige conta no ConnectomeDB e aceite dos termos (Open Access Data Use Terms), feito pelo médico. O atlas HCP-1065 já cobre os tratos. |
| **OASIS-3 / OASIS-4** | Únicas bases da lista com **doença real** (atrofia na doença de Alzheimer, PET amiloide e tau). Exigem cadastro e aprovação; proíbem reconstrução de rosto e redistribuição fora dos termos. Não podem ir para este repositório. |
| **ADNI** | Exige solicitação aprovada; política de publicação desenhada para artigos científicos. Não recomendado para Instagram. |
| **Allen Human Brain Atlas (expressão gênica, histologia)** | Os termos restringem só o uso comercial; o uso educativo não comercial com citação é permitido. Não incorporado porque o BigBrain e o Edlow já cobrem histologia e anatomia fina. Crédito, se usar: "Image credit: Allen Institute for Brain Science", com o link da página. |
| **OpenMind (MIC-DKFZ, Hugging Face)** | CC BY 4.0, mas é uma coletânea de 114 mil volumes do OpenNeuro para treinar IA, sem anatomia nova para nós. |
| **NITRC** | Portal, não base; o ATAG veio de lá. |
| **NIH 3D** | Licença por modelo (cada autor escolhe). Baixar caso a caso, conferindo a licença de cada modelo. |
| **Embodi3D** | Comunitário, licenças pouco claras. Evitar. |
| **BrainWeb** | Cérebro **simulado** (fantoma), não anatomia real. Contraria a regra de anatomia real dos vídeos. |
| **3D Slicer Sample Data** | Dados de teste de software; sem ganho sobre as bases acima. |

## Texto de crédito e transparência para a legenda

No vídeo, a nota curta (ex.: "Cérebro real de voluntário saudável (RM 7 Tesla, Lüsebrink et al., 2021). Hematoma e cirurgia simulados."). Na legenda do Instagram, ao final:

> Imagens: reconstrução 3D a partir de dados reais de pesquisa em ressonância de 7 Tesla [créditos da tabela]. Lesões e procedimentos são simulações educativas. Exames de pesquisa em 7 Tesla não substituem os exames clínicos (1,5 ou 3 Tesla) nem a avaliação médica individual.

## Derivados nossos (30/nov/2026)

- `registro/mni_para_lusebrink_afim.npy`: matriz afim 4×4 que leva coordenadas MNI (ICBM 2009) ao cérebro Lüsebrink, ajustada pela sobreposição do cérebro e dos ventrículos (atlas Allen). Validação: o núcleo subtalâmico do ATAG cai a cerca de 2 mm do núcleo subtalâmico real do QSM. Use para trazer HCP-1065, ATAG, Allen e Edlow ao cérebro 7T.
- `segmentacoes/perfurantes_esq_0.25mm.npz`: artérias perfurantes lenticuloestriadas esquerdas segmentadas na angiografia TOF de 250 µm (limiar com histerese), com a afim.
- `segmentacoes/hipocampos_0.5mm.npz`: hipocampos segmentados na T1 7T com o atlas Allen registrado como guia e refino por intensidade.
- Correção: os rótulos `rotulo_SN/STN/RN_L/R` estavam com o lado trocado; agora L = x negativo (esquerdo, RAS).

## Orelha interna e via auditiva (conferido em 1/dez/2026, para a futura série de tinnitus e vertigem)

| Base | Situação | Licença | Crédito na legenda |
|---|---|---|---|
| **IE-Map** (Ahmadi et al., Sci Rep 2021) | **Incorporado** em `iemap_orelha_interna/`: modelo da orelha interna feito a partir de RM de 126 orelhas (63 voluntários), modelos 3D de cóclea, vestíbulo, utrículo, sáculo e canais semicirculares, rotulados, além de T1, T2 e CISS a 0,2 mm. Os volumes de TC e micro-TC (cerca de 120 MB cada) ficaram de fora; estão no [Zenodo 10625570](https://zenodo.org/records/10625570). | CC BY 4.0 | "Orelha interna: IE-Map, Ahmadi et al., Sci Rep 2021 (CC BY 4.0)" |
| **OpenEar** (Sieber et al., Sci Data 2019; Zenodo 1473724) | Real e excelente: oito ossos temporais com cor verdadeira de micro-cortes, incluindo ossículos, nervos e membrana basilar. Cada peça tem de 4 a 14 GB; baixar só os modelos 3D de uma peça quando a série começar. | CC BY 4.0 | "Osso temporal: OpenEar, Sieber et al., Sci Data 2019 (CC BY 4.0)" |
| **SPL Inner Ear Atlas** (Bartling, Jakab, Kikinis) | Real, baseado em TC de painel plano. Redundante com IE-Map e OpenEar. | Termos do SPL | — |
| **OpenNeuro ds008460** (Gurer et al., 2026) | Real: mapeamento tonotópico do córtex auditivo em 7T. Útil para mostrar as faixas de frequência no tinnitus. Baixar quando a série começar. | CC0 | "Córtex auditivo 7T: Gurer et al., OpenNeuro ds008460 (CC0)" |
| **OpenNeuro ds001942** (Sitek, Gulban et al., eLife 2019) | Real: via auditiva subcortical em 7T (colículo inferior, corpo geniculado medial). Baixar quando a série começar. | CC0 | "Via auditiva 7T: Sitek et al., eLife 2019 (OpenNeuro ds001942, CC0)" |
| **OpenNeuro ds009047** | **Não encontrado**: o OpenNeuro nega acesso a esse número (inexistente ou privado). Não usar. | — | — |
