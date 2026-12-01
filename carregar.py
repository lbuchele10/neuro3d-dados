"""Carrega os volumes do neuro3d-dados, juntando arquivos divididos em partes.

    from carregar import vol, tratos
    t1 = vol('grade_0.5mm/t1')            # float16 -> use .astype('float32')
    cst = tratos('projection_CST_L')      # lista de fibras (N x 3, mm MNI)
"""
import glob, os
import numpy as np

RAIZ = os.path.dirname(os.path.abspath(__file__))


def vol(rel):
    p = os.path.join(RAIZ, rel)
    if os.path.exists(p + '.npz'):
        return np.load(p + '.npz')['a']
    partes = sorted(glob.glob(p + '.parte*.npz'), key=lambda f: int(f.rsplit('parte', 1)[1].split('.')[0]))
    if not partes:
        raise FileNotFoundError(rel)
    return np.concatenate([np.load(f)['a'] for f in partes], axis=0)


def tratos(nome):
    z = np.load(os.path.join(RAIZ, 'hcp1065_tratos', nome + '.npz'))
    p, i = z['pontos_mni_mm'].astype(np.float32), z['inicio']
    return [p[i[k]:i[k + 1]] for k in range(len(i) - 1)]
