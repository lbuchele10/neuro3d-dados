# neuro3d-dados

Dados de RM processados para os vídeos neuro 3D do @drluizcarlosbuchele. O motor de renderização está em `lbuchele10/neuro3d-motor`.

- `FONTES.md`: cada base, licença, crédito para a legenda e bases avaliadas e recusadas.
- `carregar.py`: `vol('grade_0.5mm/t1')` junta arquivos divididos em partes; `tratos('projection_CST_L')` devolve as fibras.
- `indice_*.json`: forma, tipo e arquivos de cada volume.
- `scripts/`: como cada volume foi gerado (download, segmentação, malhas).

Formato: `.npz` comprimido (chave `a`), volumes contínuos em float16, máscaras em bool. Arquivos acima de 90 MB são divididos ao longo do primeiro eixo (`.parte0`, `.parte1`…).

## Espaços e grades

| Pasta | Espaço | Grade |
|---|---|---|
| `grade_0.5mm/` | Lüsebrink, mundo da T1 (RAS mm) | 320×440×440, afim em `afins.json` (`A_ds2`) |
| `grade_1mm/` | idem | 160×220×220 |
| `roi_0.25mm/` | idem, recorte dos núcleos profundos | `roi_affine` |
| `dti_0.8mm/` | idem | afim da FA original |
| `edlow_exvivo/` | MNI | ver `edlow_exvivo/afins.json` |
| `hcp1065_tratos/`, `atag_7t/`, `allen_3d_2020/` | MNI | pontos em mm / NIfTI originais |
| `bollmann_tof140/` | sujeito 2 de Bollmann 2022 | 1092×1456×140 a 0,14 mm, afim em `afim.json` |

Para recriar do zero: `scripts/fetch.sh` (Lüsebrink, extração por faixa de bytes do tar), depois os scripts de segmentação.
