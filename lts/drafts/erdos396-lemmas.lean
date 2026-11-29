-- Unchecked drafts: not yet compiled. Each theorem restates an easy step of the Erdos 396
-- reduction tree on Left to Solve. On Nov 29, 2026 every one of those steps already had an open PR
-- by someone else, so these were not filed. See HANDOFF.md.

import Mathlib

open Finset

theorem tA : ∀ n p j : ℕ, 0 < p → 2 * (n / p ^ j) ≤ (2 * n) / p ^ j := by
  intro n p j _
  exact Nat.mul_div_le_mul_div_assoc 2 n (p ^ j)

theorem tB : ∀ n p j : ℕ, 0 < p → (2 * n) / p ^ j - 2 * (n / p ^ j) ≤ 1 := by
  intro n p j hp
  have hq : 0 < p ^ j := pow_pos hp j
  generalize p ^ j = q at hq ⊢
  have h1 := Nat.mod_add_div n q
  have h2 := Nat.mod_lt n hq
  have h3 : (2 * n) / q < 2 * (n / q) + 2 := by
    rw [Nat.div_lt_iff_lt_mul hq]
    nlinarith
  omega

theorem tC : ∀ n p j : ℕ, p.Prime → 1 ≤ j → p ^ j ≤ 2 * (n % p ^ j) → p ^ j ≤ 2 * n := by
  intro n p j _ _ h
  have := Nat.mod_le n (p ^ j)
  omega

theorem tD : ∀ n p : ℕ, p.Prime → 0 < n → ∀ j : ℕ, Nat.log p (2 * n) < j → (2 * n) / p ^ j = 0 := by
  intro n p hp _ j hj
  exact Nat.div_eq_of_lt (Nat.lt_pow_of_log_lt hp.one_lt hj)

theorem tE : ∀ n p : ℕ, n / p / p = n / p ^ 2 := by
  intro n p
  rw [Nat.div_div_eq_div_mul, sq]

theorem tF : ∀ n p j : ℕ, 0 < p → (p ^ j ≤ 2 * (n % p ^ j) ↔ 2 * (n / p ^ j) + 1 ≤ (2 * n) / p ^ j) := by
  intro n p j hp
  have hq : 0 < p ^ j := pow_pos hp j
  generalize p ^ j = q at hq ⊢
  have h1 : 2 * n = 2 * (n % q) + q * (2 * (n / q)) := by
    have := Nat.mod_add_div n q
    nlinarith
  have h2 := Nat.mod_lt n hq
  rw [h1, Nat.add_mul_div_left _ _ hq]
  have key : 1 ≤ 2 * (n % q) / q ↔ q ≤ 2 * (n % q) := by
    rw [Nat.le_div_iff_mul_le hq, one_mul]
  have key2 : 2 * (n % q) / q < 2 := by
    rw [Nat.div_lt_iff_lt_mul hq]
    omega
  generalize 2 * (n % q) / q = t at key key2 ⊢
  generalize 2 * (n % q) = s at key ⊢
  omega

theorem tG : ∀ n p i : ℕ, i < p → i ≤ n → p ∣ n - i → n % p = i := by
  intro n p i hip hin hd
  obtain ⟨k, hk⟩ := hd
  have : n = i + p * k := by omega
  rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hip]

theorem tH1 : ∀ p m : ℕ, p.Prime → padicValNat p m = m.factorization p := by
  intro p m hp
  exact (Nat.factorization_def m hp).symm

theorem tH2 : ∀ p m : ℕ, p.Prime → m.factorization p = padicValNat p m := by
  intro p m hp
  exact Nat.factorization_def m hp

theorem tK : ∀ t p : ℕ, p ∣ t → p ≤ 2 * (t / p) → p ^ 2 ≤ 2 * t := by
  intro t p hd h
  have e := Nat.mul_div_cancel' hd
  calc p ^ 2 = p * p := sq p
    _ ≤ p * (2 * (t / p)) := Nat.mul_le_mul_left p h
    _ = 2 * (p * (t / p)) := by ring
    _ = 2 * t := by rw [e]

theorem tM : ∀ p m r : ℕ, p ≤ 2 * (m / p ^ r % p) → p ^ (r + 1) ≤ 2 * (m % p ^ (r + 1)) := by
  intro p m r h
  rw [Nat.mod_pow_succ, pow_succ]
  nlinarith [Nat.zero_le (m % p ^ r), Nat.zero_le (p ^ r)]

theorem tL : ∀ p m j : ℕ, p ^ j ≤ 2 * (m % p ^ j) → ∃ r : ℕ, p ≤ 2 * (m / p ^ r % p) := by
  intro p m j h
  by_contra hne
  push_neg at hne
  have claim : ∀ j : ℕ, 2 * (m % p ^ j) + 1 ≤ p ^ j := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Nat.mod_pow_succ, pow_succ]
      have := hne j
      nlinarith [Nat.zero_le (p ^ j)]
  have := claim j
  omega

theorem tP : ∀ n p L : ℕ, p.Prime → 0 < n → p ^ L ∣ n + 1 → ∀ j ∈ Finset.Icc 1 L, p ^ j ≤ 2 * (n % p ^ j) := by
  intro n p L hp _ hd j hj
  rw [Finset.mem_Icc] at hj
  have hdj : p ^ j ∣ n + 1 := (pow_dvd_pow p hj.2).trans hd
  have h2 : 2 ≤ p ^ j := by
    calc 2 ≤ p := hp.two_le
      _ = p ^ 1 := (pow_one p).symm
      _ ≤ p ^ j := Nat.pow_le_pow_right hp.pos hj.1
  generalize p ^ j = q at hdj h2 ⊢
  obtain ⟨k, hk⟩ := hdj
  have hk0 : 0 < k := by
    rcases Nat.eq_zero_or_pos k with h | h
    · subst h; omega
    · exact h
  have : n % q = q - 1 := by
    have e : n = (q - 1) + q * (k - 1) := by
      obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
      simp only [Nat.add_sub_cancel]
      have : q * (k' + 1) = q * k' + q := by ring
      omega
    rw [e, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  omega

theorem tI : ∀ p m v : ℕ, p.Prime → ¬ p ^ (v + 1) ∣ m → padicValNat p m ≤ v := by
  intro p m v _ h
  by_contra hc
  push_neg at hc
  exact h ((pow_dvd_pow p hc).trans pow_padicValNat_dvd)

theorem tJ : ∀ a b : ℕ, 0 < a → 0 < b → (∀ p : ℕ, p.Prime → a.factorization p ≤ b.factorization p) → a ∣ b := by
  intro a b ha hb h
  rw [← Nat.factorization_le_iff_dvd ha.ne' hb.ne', Finsupp.le_iff]
  intro p _
  by_cases hp : p.Prime
  · exact h p hp
  · simp [Nat.factorization_eq_zero_of_not_prime _ hp]

theorem tKum : ∀ p X : ℕ, p.Prime → (Nat.centralBinom X).factorization p ≤ ((Icc 1 (Nat.log p (2 * X))).filter fun j => p ^ j ≤ 2 * (X % p ^ j)).card := by
  intro p X hp
  haveI := Fact.mk hp
  rw [Nat.factorization_def _ hp, Nat.centralBinom_eq_two_mul_choose, two_mul,
    padicValNat_choose' (b := Nat.log p (X + X) + 1) (Nat.lt_succ_self _)]
  apply le_of_eq
  apply congrArg Finset.card
  ext j
  simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_Icc]
  omega

theorem tKumIco : ∀ p X : ℕ, p.Prime → (Nat.centralBinom X).factorization p ≤ ((Ico 1 (2 * X + 1)).filter fun j => p ^ j ≤ 2 * (X % p ^ j)).card := by
  intro p X hp
  haveI := Fact.mk hp
  rw [Nat.factorization_def _ hp, Nat.centralBinom_eq_two_mul_choose,
    show 2 * X = X + X by ring,
    padicValNat_choose' (b := X + X + 1) (Nat.lt_succ_of_le (Nat.log_le_self _ _))]
  apply le_of_eq
  apply congrArg Finset.card
  ext j
  simp only [Finset.mem_filter, Finset.mem_Ico]
  omega

theorem tSum : ∀ p X : ℕ, p.Prime → (Nat.centralBinom X).factorization p ≤ ∑ j ∈ Icc 1 (Nat.log p (2 * X)), ((2 * X) / p ^ j - 2 * (X / p ^ j)) := by
  intro p X hp
  refine (tKum p X hp).trans ?_
  rw [Finset.card_filter]
  apply Finset.sum_le_sum
  intro j _
  split_ifs with h
  · have := (tF X p j hp.pos).mp h
    omega
  · exact Nat.zero_le _

theorem tDig : ∀ p d : ℕ, 2 ≤ p → ((Finset.range (p ^ d)).filter (fun c => ∀ r ∈ Finset.range d, 2 * ((c / p ^ r) % p) < p)).card ≤ ((p + 1) / 2) ^ d := by
  intro p d hp
  induction d with
  | zero =>
    simp only [pow_zero]
    exact (Finset.card_filter_le _ _).trans (by simp)
  | succ d ih =>
    set S := (Finset.range (p ^ d)).filter (fun c => ∀ r ∈ Finset.range d, 2 * ((c / p ^ r) % p) < p) with hS
    set T := (Finset.range p).filter (fun a => 2 * a < p) with hT
    have hTc : T.card = (p + 1) / 2 := by
      have : T = Finset.range ((p + 1) / 2) := by
        ext a; simp only [hT, Finset.mem_filter, Finset.mem_range]; omega
      rw [this, Finset.card_range]
    calc ((Finset.range (p ^ (d + 1))).filter (fun c => ∀ r ∈ Finset.range (d + 1), 2 * ((c / p ^ r) % p) < p)).card
        ≤ ((S ×ˢ T).image (fun x => x.2 + p * x.1)).card := by
          apply Finset.card_le_card
          intro c hc
          simp only [Finset.mem_filter, Finset.mem_range] at hc
          obtain ⟨hc1, hc2⟩ := hc
          rw [Finset.mem_image]
          refine ⟨(c / p, c % p), ?_, ?_⟩
          · simp only [hS, hT, Finset.mem_product, Finset.mem_filter, Finset.mem_range]
            refine ⟨⟨?_, ?_⟩, Nat.mod_lt c (by omega), ?_⟩
            · rw [Nat.div_lt_iff_lt_mul (by omega), ← pow_succ]; exact hc1
            · intro r hr
              have := hc2 (r + 1) (by omega)
              rwa [pow_succ', ← Nat.div_div_eq_div_mul] at this
            · have := hc2 0 (by omega)
              simpa using this
          · exact Nat.mod_add_div c p
      _ ≤ (S ×ˢ T).card := Finset.card_image_le
      _ = S.card * ((p + 1) / 2) := by rw [Finset.card_product, hTc]
      _ ≤ ((p + 1) / 2) ^ d * ((p + 1) / 2) := Nat.mul_le_mul_right _ ih
      _ = ((p + 1) / 2) ^ (d + 1) := (pow_succ _ _).symm
