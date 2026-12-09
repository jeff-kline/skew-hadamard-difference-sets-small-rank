# L2 cold examiner, Phase 1: attack on S1, S2, S3, S6 (2026-12-09)

Model and effort: Claude Opus 5.5, xhigh (as briefed).

**Read:** `BRIEF.md`, `STATEMENTS.md`, the v0.1.0 paper `paper/main.tex` (Sections 1–8 in full), v0.1.0 `code/status_map.py`, `code/poly_screen.py`, `code/checks.tsv` and the logs `evidence/poly_screen_p3*.log`.

**Not opened:** `../skew-hds-exp-p2-screen-2026-12-09/` and everything under `L1/`. The LEDGER line saying that L1's report exists appeared in a harness notice; I did not read the report.

**Scripts:** all in `L2/`, written from the paper's definitions. None imports or reuses `poly_screen.py` or `status_map.py`.
- `criterion.py` implements the (T)/(P) criterion with restricted data, plus sweeps.
- `restricted_kernel.py` builds exact F_p kernels from Lemma R in its Legendre form, with the weight computed from the flag definition, and runs a Paley positive control.
- `s3_routes.py` works out which input excludes which rank-five group.

Logs are `criterion.log`, `restricted_kernel.log` and `s3_routes.log`. Total CPU was about 44 s, single core, under `nice -n 19`.

## Verdicts

| Statement | Verdict | One line |
|---|---|---|
| S1 (Proposition Q) | **SURVIVED-ATTACK** | Every hypothesis that the proof of Proposition 5.10 uses survives restriction to V0^⊥ with (a_C, α − w(S), r', I). No break was found, and Proposition 5.10's own proof was re-checked. |
| S2 | **SURVIVED-ATTACK** | S1 with S = {5} and I = ∅. It is literally the rank-four argument run on {y_5 = 0}. No cited input is needed. |
| S3 | **SURVIVED-ATTACK** | The case analysis closes for all s. The equal-factor theorem (EF) can be replaced by the Chen–Xiang–Sehgal bound (CXS) plus Proposition 5.10 at one group. See the dependency list below. |
| S6 | **SURVIVED-ATTACK** | The criterion provably never fires for C_p^m. I give a closed form and a sweep over m ≤ 61. |

"SURVIVED-ATTACK" means that the attacks listed below failed. It is not a verification of L1's proof; that is Phase 2. My own reconstructions are labelled PROVED where I give the complete argument.

---

## S1 (Proposition Q)

Notation: V0 = span(ē_i : i ∈ S), X_C = span(ē_i : i ∈ C), α' = α − w(S), r' = |C|, k = |I|, I ⊆ C. ε' is ε restricted to V0^⊥ = {y : y_S = 0}, which is F_p^C.

### Attack 1: weight additivity (trap 1)

All of the following are PROVED.
- **Weight of V0.** The projection π_k : Ḡ → Ḡ/T_{k−1} is the coordinate projection onto B_k = {i : a_i ≥ k}. So π_k(V0) = X_{S∩B_k} and w(V0) = Σ_k #{i∈S : a_i ≥ k} = Σ_{i∈S} a_i = w(S).
- **Additivity for V' ≤ X_C.** π_k(V0 + V') = X_{S∩B_k} ⊕ π_k(V'), where π_k(V') ≤ X_{C∩B_k}. These are complementary coordinate subspaces, so the sum is direct. Hence w(V0 ⊕ V') = w(S) + w(V'), and w(V') equals the weight computed from the list a_C alone.
- **Only subadditivity is needed.** The proof needs only w(V0 + V') ≤ w(V0) + w(V'). That holds for every V0, because dim π_k is subadditive.
- **Additivity fails for non-coordinate V0.** Take G = (3,3,2,2,1), V0 = span(ē_1 + ē_5) and V' = span(ē_1). Then w(V0) = 3 and w(V') = 3, but w(V0 + V') = w(span(ē_1, ē_5)) = 4. This does not affect S1, which uses coordinate V0 only.
- COMPUTED: with the weight computed from the definition (dim V − dim(V ∩ T_{k−1}) in the full space), additivity holds for all 212 subspaces V' of F_3^C in three (a, S) pairs, and for all 28 in a fourth (`restricted_kernel.log` §A2, 0 failures).

### Attack 2: does a lemma use the full space or the full list a? (trap 2)

All of the following are PROVED.
- **Shape of V.** V ⊇ V0 if and only if V = V0 ⊕ V' with V' = V ∩ X_C (write v = v_S + v_C with v_S ∈ V0). Then V^⊥ = {y : y_S = 0, y_C ∈ V'^⊥}, where V'^⊥ is taken in F_p^C.
- **P1.** For allowed V ⊇ V0 and β supported on C with |β| = d, Lemma P1 gives Σ_{z ∈ V'^⊥} ε'(z) z^β = 0. A β that meets S gives the trivial identity, because y_S = 0 on V^⊥. This is P1 for ε' on F_p^{r'}, with "allowed" read as w(V') ≤ α' − 1.
- **P2.** ε'(tz) = t^d ε'(z) is inherited from ε. So the layers of ε' are |e| = (2r' − 1 − 2c)d, c = 0, …, r' − 1.
- **P3.** This is a statement about F_p^{r'} in general and needs no change.
- **P5.** Σ_{z∈F_p^C} ε'(z)² = p^{r'} − 1 ≡ −1. Every nonzero z gives a nonzero y = (0_S, z), so ε'(z) = ±1. This needs r' ≥ 1, which is why C ≠ ∅ is required: at C = ∅ the sum is 0 and there is no contradiction. The sign (−1)^{r'} in P3 multiplies the sum of pair coefficients c_e c_{e'}, so the contradiction 0 ≠ −1 does not depend on it.
- **Lemma M.** Take I_j ⊆ C and 1_{W'}(z) = Π_j(1 − (v_j·z)^{2d}) on F_p^C. The coefficient-extraction argument (exponents at most 2d = p − 1, vanishing on Π X_j) is unchanged. Its hypothesis becomes w(V0 + span(v_j)) ≤ α − 1.
- **Lemma W.** For v_1..v_u ∈ X_C and l_1..l_j ∈ X_I with I ⊆ C, the bound is w(span) ≤ t_u(a_C) + t_j(a_I), because dim π_k(X_C) = #{i∈C : a_i ≥ k}. Combined with subadditivity, w(V0 + span) ≤ w(S) + t_u(a_C) + t_j(a_I) ≤ α − 1 if and only if t_u(a_C) + t_j(a_I) ≤ α' − 1. That is exactly U_c computed from (a_C, α', I). Using t_u(a) in place of t_u(a_C) would also be valid but weaker, since t_u(a_C) ≤ t_u(a).
- **Lemma P4.** It is not needed (Proposition 5.10 uses M). Its restricted form follows the same way.

### Attack 3: every place where r, a or α enters the proof of Proposition 5.10 (trap 3)

All of the following are PROVED.
- **Definitions.** In U_c, t_u(a) becomes t_u(a_C), α − 1 becomes α' − 1, and t_{c−u}(a_I) keeps I ⊆ C. Since α' ≥ 1 (because w(S) ≤ α − 1), U_0 = 0, so h and c_0 exist. The bound h ≤ r − 1 becomes r' − 1, because there are r' layers.
- **Step 0** uses only monotonicity of t_u in u, so it is unchanged.
- **Step 1.**
  - |θ| = 2dr' − (2r' − 1 − 2c)d = (2c + 1)d, and θ_I = 2dk − e_I ≥ 2dj.
  - The j vectors supported on I and the u vectors supported on C are chosen inside C.
  - Lemma M (restricted) and (∗) with (−1)^{r'} give the vanishing sum.
  - |e' + θ| = 2dr' + 2d(c − c'). The inequality chain e'_I ≤ e_I + 2d(c − c') ≤ 2d(k − c' + U_{c'}) is unchanged.
- **Step 2.** n = r' − 1 − c − c', and (T) becomes c_0 + h + 2 ≥ r'. In (P), e_I + e'_I ≤ 2d(k + n) gives U_c + U_{c'} < r' − 1 − k.
- **Σ a_i = 2α + 1 is never used.** The restricted data violate it: Σ a_C = 2α' + 1 + w(S). The proof of Proposition 5.10 never uses Σ a_i = 2α + 1. It is used only in Lemma codim and Proposition R2, which Proposition 5.10 does not call.

### Attack 4: Proposition 5.10 itself

PROVED: I re-derived Steps 0–2 line by line and found no error.
- The induction is strong induction over layers. For c ≤ c_0 a whole layer vanishes.
- The case c' = c forces e' = e.
- The case c' > h is excluded by (T) because c > c_0.
- Step 2's bound gives 2d(2k − c − c' + U_c + U_{c'}) + 2 ≤ 2d(k + n), hence U_c + U_{c'} < r' − 1 − k, which contradicts (P).

### Attack 5: edge cases

All PROVED.
- **r' = 1.** The criterion always holds: h = c_0 = 0 and (T) reads 2 ≥ 1. That needs a_{i0} ≥ α + 2, which Proposition R2 already excludes. Consistent.
- **r' = 2 with I = ∅.** It always holds: h = 1, (T) holds and (P) is vacuous. This is the case of an allowed coordinate subspace of codimension 2, which Lemma codim already excludes. Consistent.
- **r' = 3 with I = ∅.** It holds if and only if w(S) + max a_C ≤ α − 1, that is, an allowed subspace of codimension 2 exists. This is again consistent with Lemma codim.

### Attack 6: trap 4 (Remark 5.11 controls)

**There is no conflict.** The v0.1.0 test asks whether the full kernel K is isotropic for B(φ,ψ) = Σ_{y∈Ḡ*} φψ. S1 asks whether the restricted kernel K'(S) is isotropic for B'(φ,ψ) = Σ_{y∈V0^⊥} φψ. The restricted kernel is cut out by the subset of congruences with V ⊇ V0 and contains the restriction of K.

The true ε must satisfy both Σ_{Ḡ*} ε² = −1 and Σ_{V0^⊥} ε² = −1. These are two different quadratic conditions; neither implies the other, and both follow from ε(y)² = 1 for every y ≠ 0. In this sense the restricted test is not "stronger" by implication. It is a further necessary condition that the v0.1.0 screen never applied.

COMPUTED at p = 3 (`restricted_kernel.log` §B and §C):
- **v0.1.0 full kernels reproduced** with different code (Legendre form, exact elimination):
  - (2,2,2,1): dimension 20, isotropic.
  - (1^5): dimension 86, Gram rank 51.
  - (3,3,3,1,1): dimension 50, isotropic.
  - (3,3,2,2,1): dimension 63, **Gram rank 9 (not isotropic)**.

  All four match `evidence/poly_screen_p3*.log`.
- **(3,3,2,2,1) under the restricted form.** On the same full kernel K, the form summed over {y_5 = 0} only has **Gram rank 0**. The restricted kernel with S = {5} has dimension 20 and is **isotropic**.
- **The two Remark 5.11 controls.** For (3,3,3,2,1,1) and (4,4,3,2,1,1) with S = the two parts equal to 1, the restricted kernels have dimension 20 and are **isotropic**. Their full kernels are not isotropic according to the v0.1.0 log; I did not recompute those, because F_3^6 would need about 56k subspaces.

### Attack 7: other places where S1 fires

COMPUTED, all ISOTROPIC as S1 predicts:
- p = 3: (2,2,2,2,1), (3,3,3,3,1) and (4,4,3,3,2,1).
- p = 3: (4,4,4,2,2,1) with S = {6}, r' = 5. With this S the criterion fires only with I ≠ ∅, for example I = the parts (2,2), where U = (0,1,1,0,0), h = 4, c_0 = 1 and (P) at (2,2) reads 2 ≥ 2. So the I ≠ ∅ branch of Step 1 is exercised. (The group also has the witness S = the parts (2,1) with I = ∅.)
- p = 7: (2,2,2,2,1) with S = {5}. The kernel has dimension 200 out of 400 and is isotropic.

**Positive control (Paley).** The real SHDS sign functions of C_3^3, C_3^5, C_7^3 and C_3^7 were computed from the Fourier transform. The maximum error |ε − ±1| is below 1e−15, and sign-model property (b) holds exactly. Every restriction tested lies in its restricted kernel (`eps_in_kernel=True`), so those kernels are not isotropic, as they must not be:
- every S with |S| ≤ α − 1 for C_3^3, C_3^5 and C_7^3;
- for C_3^7, |S| = 1 and 2 only (S = ∅ was skipped because it needs 99463 planes).

**Cross-check of the coordinator's count** (information, not part of S1's proof). With my own implementation, S1 closes **17 of the 74** groups of order ≤ p^17 that v0.1.0 leaves open. The list is in `criterion.log`. This agrees with the count in STATEMENTS.md; I did not see their list.

---

## S2 (rank five, a_1 + a_5 ≤ α − 1)

**SURVIVED-ATTACK, with a direct proof (PROVED).** Take S = {5}, so w(S) = a_5 ≤ α − 1.

1. For every v ∈ X_{1..4}, span(ē_5, v) has weight at most a_5 + a_1 ≤ α − 1, so it is allowed.
2. On {y_5 = 0} ≅ F_p^4, Lemma P1 holds for W' = F_p^4 and for every W' = v^⊥. That is exactly the system that the rank-four proof (Section 5.1) uses.
3. c = 0 kills E'_{7d}, and c = 1 with I_1 = {1..4} kills E'_{5d}.
4. So ε' = E'_d + E'_{3d} has degree 3d, and 2·3d < 8d. Lemma P5(i) with r' = 4 then gives the contradiction.

Equivalently, S1 with (a_1..a_4, α − a_5, 4, ∅): c_0 ≥ 1, h = 3, (T) holds and (P) is vacuous.

- **Boundary.** Equality a_1 + a_5 = α − 1 is allowed. α ≥ 3 follows from the hypothesis. The proof works for every p ≡ 3 (mod 4), and d odd is not used beyond P2.
- **Cited inputs:** none.
- COMPUTED: across all 19149 rank-five partitions with m ≤ 61 that meet the hypothesis, the S1 criterion with S = {5} and I = ∅ fires every time (0 failures). The restricted kernels are isotropic for (2,2,2,2,1) at p = 3 and p = 7, and for (3,3,2,2,1) and (3,3,3,3,1) at p = 3.
- **S2 strictly extends Theorem 3** (a_5 ≤ a_4). Groups it newly closes include:
  - C_{p^2}^4 × C_p, of order p^9;
  - C_{p^3}^2 × C_{p^2}^2 × C_p, of order p^11. This is one of the two groups that v0.1.0 Open question 1 left open.

---

## S3 (rank five, so C_p^5)

**SURVIVED-ATTACK (PROVED as a case analysis, given S2 and the cited inputs).** Let G be a rank-five p-group with an SHDS.
- v ≡ 3 (mod 4) is elementary (λ = (v − 3)/4 is an integer, and the order is odd by definition). It forces p ≡ 3 (mod 4) and m = 2α + 1 odd. Johnsen and Camion–Mann are not needed, because G is already a p-group.
- If s = 1, then G = C_p^5.
- If s ≥ 2, then **EF** gives a_1 = a_2 = s, and **CXS** gives m ≥ 4s − 1. CXS is replaceable: with a_1 = a_2, Proposition R2 gives the same bound (Remark 3.6).
- **m = 4s − 1** (α = 2s − 1): S2 needs a_5 ≤ s − 2, where a_3 + a_4 + a_5 = 2s − 1.
  - If a_5 ≥ s − 1, then 3(s − 1) ≤ 2s − 1, so s ≤ 2.
  - So for s ≥ 3, S2 applies.
  - For s = 2 the parts are (1,1,1), so G = C_{p^2}^2 × C_p^3, which **Theorem 2 (s = 2)** excludes. S1 does not exclude it (no witness).
- **m = 4s + 1** (α = 2s): S2 needs a_5 ≤ s − 1. If a_5 ≥ s, all five parts equal s, so 5s = 4s + 1 and s = 1, a contradiction.
- **m ≥ 4s + 3:** a_5 ≤ s ≤ α − 1 − s, so S2 applies. Corollary 2 is not needed.
- COMPUTED: a sweep over all rank-five partitions with m ≤ 101 leaves no group uncovered (EF 410458, CXS 17864, Theorem 2: 1, S2: 2474, elementary: 1).

### Where each input enters (trap 7)

- **Main route.** EF (a_1 = a_2) at every non-elementary group, then Proposition R2 or CXS for m ≥ 4s − 1, then Theorem 2 at C_{p^2}^2 × C_p^3, then S2 for everything else.
- **EF can be dropped (alternative route).** With CXS, every rank-five group with a_1 > a_2 and m ≥ 4s − 1 is excluded by S2, except **C_{p^3} × C_{p^2}^4**. v0.1.0's own Proposition 5.10 excludes that group with I = the four parts equal to 2:
  - U = (0, 1, 0) and h = 2, c_0 = 1;
  - (T) reads 5 ≥ 5;
  - (P) reads 0 ≥ 0.

  Proof of coverage for all m:
  - When a_2 < a_1, CXS forces m ≤ 5s − 4.
  - For s ≥ 7, a_5 ≤ ⌊(m − s)/4⌋ ≤ (m − 3)/2 − s whenever m ≥ 3s + 6, and m ≥ 4s − 1 ≥ 3s + 6 there. So S2 covers every such group.
  - For s ≤ 6, m ≤ 26, and the enumeration to m ≤ 61 covers it (COMPUTED, `s3_routes.log` (i)).

  This removes the dependence on EF, whose primary source the paper could not access.
- **Without both EF and CXS**, the internal tools (Proposition R2, Lemma A, Theorem 2, S1) leave **C_{p^3} × C_{p^2}^2 × C_p^2** (order p^9) for m ≤ 61 (COMPUTED). So at least one of EF and CXS is needed. I did not prove that this is the only survivor for all m.
- **Johnsen / Camion–Mann order theorem:** not needed for S3 as stated; it is needed only to extend S3 from p-groups to all abelian groups.
- **Corollary 2:** not needed.

---

## S6 (no elementary abelian group is excluded)

**SURVIVED-ATTACK, with a closed-form proof (PROVED).** Take a = 1^m with m = 2α + 1 and α ≥ 1, s = |S| ≤ α − 1, α' = α − s, r' = 2α' + 1 + s and k = |I|. Then t_u(a_C) = u for u ≤ r', and t_j(a_I) = min(j, k).
- For c ≤ α' − 1, U_c = c.
- For c ≥ α', U_c = α' − 1 − k if k ≤ α' − 1, and U_c is undefined if k ≥ α'.
- **If k ≥ α':** h = c_0 = α' − 1, and (T) asks 2α' ≥ 2α' + 1 + s, which is false.
- **If k ≤ α' − 1:** c_0 = α' − 1 and h = r' − 1. The pair c = c' = α' is admissible (2α' ≤ r' − 1 = 2α' + s). (P) asks 2(α' − 1 − k) ≥ 2α' + s − k, that is, −2 − k ≥ s, which is false.

So the criterion never fires for C_p^m.

COMPUTED:
- no firing for any S and I with m ≤ 61;
- 0 mismatches against the closed form (U, h, c_0, (T), (P)) for α ≤ 30, every s and every k;
- the Paley positive control above.

---

## Consequences for the v0.2.0 text

These follow if S1 and S2 stand. They are not defects in v0.1.0's theorems, but some v0.1.0 sentences become false or misleading.

1. **Open question 1** says that the mod-p congruences of Lemma R "do not suffice for the methods of this paper" for C_{p^3}^2 × C_{p^2}^2 × C_p, and that "a proof would presumably need congruences modulo p^2". Under S2 both statements are wrong for that group: the restricted mod-p argument excludes it. The other group, C_{p^3}^2 × C_{p^2} × C_p^3 = (3,3,2,1,1,1), has no S1 witness, and its restricted kernels at p = 3 for S = {6} and S = {4,5,6} are not isotropic (information only).
2. **Open question 3** says "for the groups … that the congruences do not exclude at p = 3 (Remark 5.11 and item 1 above), a proof would presumably need congruences modulo p^2". This is false for (4,4,3,2,1,1), (3,3,3,2,1,1) and (3,3,2,2,1).
3. **Remark 5.11** should say that non-isotropy of the full kernel is only one quadratic test.
4. **Other places that change:**
   - the sentence after Corollary 1 ("The other two … remain open");
   - the counts in Figure 1;
   - Theorem 3, which S2 supersedes.
5. **For the S1 write-up**, the proof should:
   - restate Lemma W for X_C (using t_u(a_C));
   - state that P1 is used with β supported on C;
   - state that P3 and P5 are used with r';
   - note that only subadditivity of w is needed;
   - note that Proposition 5.10's proof never uses Σ a_i = 2α + 1, since the restricted data violate it.

## Process note

One shell command accidentally invoked `<venv python> -`, which reads its program from stdin, against the brief. It received no program text, waited on stdin, and was stopped with TaskStop. No code ran, and I confirmed afterwards that no L2 Python process remained. All scripts were then run by path with `-I` and `nice -n 19`.
