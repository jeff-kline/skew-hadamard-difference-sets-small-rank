| type | allowed V | kernel dim | Gram rank | survivor set S (k) | kernel vs span S |
|---|---|---|---|---|---|
| (4,4,4,1,1,1) | 2407 | 140 | 0 (isotropic) | 140 (k=3); by degree 6/50/63/21 | **equal**; no pairs in S |
| (4,4,2,2,2,1) | 4855 | 162 | 0 (isotropic) | 162 (k=4); 6/50/102/4 | **equal**; no pairs in S |
| (3,3,3,3,2,1) | 11416 | 166 | 0 (isotropic) | 182 (k=0) | kernel ⊊ span S; no pairs in S |
| (3,3,3,2,2,2) | 11377 | 179 | 0 (isotropic) | 182 (k=0) | kernel ⊊ span S; no pairs in S |
| (2,2,2,2,2,1) | 11376 | 182 | 0 (isotropic) | 182 (k=0) | **equal**; no pairs in S |
| control (4,4,3,2,1,1) | 1975 | 171 | 12 | not claimed | — |
| control (3,3,3,2,1,1) | 1939 | 187 | 24 | not claimed | — |
| control (3,3,2,2,2,1) | 4828 | 171 | 2 | not claimed | — |
| control (2,2,2,1,1,1) | 1900 | 200 | 36 | not claimed | — |
| control (3,3,2,1,1,1) | 1939 | 179 | 18 | not claimed | — |

Logs: `v_kernel_t1.log`, `v_kernel_rest.log`. Every number agrees with the report (140, 162, 166, 179; controls 171/12, 187/24, 171/2) and with the release/campaign screen logs (2,2,2,1,1,1: 200/36; 3,3,2,1,1,1: Gram rank 18). For the two above-boundary targets the degree-5d projection ranks are 110 and 123, i.e. 126 minus 16 = [x^5]\,(1+x+x^2)^4 and minus 3 = [x^5]\,(1+x+x^2)^3, matching the report's exact-kernel predictions. The kernel equals the predicted survivor span for both boundary targets, so at p = 3 the Theorem-G kills are exactly the level-1 information there, as the report says.
