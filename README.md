# Projekti 2: Weighted PageRank për Rrjete Citimesh Shkencore

**Studenti:** Henri Kondakciu  
**Grupi:** Grupi 2 (fshn)  
**Lënda:** Modelim në Fizikë  

## 1. Përshkrimi i Modelit
Ky projekt implementon algoritmin *Weighted PageRank* për të vlerësuar rëndësinë e artikujve shkencorë brenda një rrjeti citimesh prej 15 nyjesh. Ndryshe nga algoritmi klasik, ky model merr parasysh peshën e lidhjeve (numrin e citimeve ose bashkëautorësinë) për të shpërndarë vlerat e rangimit.

## 2. Formulimi Matematikor
Tranzicioni i peshuar i matricës $M$ llogaritet bazuar në peshën e lidhjeve nga nyja $i$ tek nyja $j$:

$$M_{j,i} = \frac{w(i, j)}{\sum_{k} w(i, k)}$$

Ekuacioni i përditësimit me metodën e fuqisë (*Power Iteration*):
$$v^{(t+1)} = d \cdot M v^{(t)} + \frac{1-d}{N} \mathbf{1}$$

Ku $d = 0.85$ është faktori i amortizimit (*damping factor*).

## 3. Struktura e Repozitorit
* `src/ranking/`: Ndërtimi i matricës dhe algoritmi PageRank.
* `src/analysis/`: Skanimi i stabilitetit të parametrit $d$.
* `src/visualization/`: Vizualizimi i rrjetit me NetworkX.
* `scripts/`: Skripti kryesor i ekzekutimit `run_weighted.py`.
* `results/figures/`: Grafiku i gjeneruar i rrjetit.

## 4. Ekzekutimi
Instaloni varësitë dhe nisni simulimin:
```bash
pip install -r requirements.txt
python scripts/run_weighted.py