import Mathlib.Data.Finset.Basic

/-!
# Two Trees: Correspondence Is Not Descent  (Crowley, Lecture 01, Lean check)

## What this file checks

1. `Laminar F` says: any two groups in the family `F` are disjoint, or one
   contains the other.  This is my formalization of Darwin's phrase "groups
   subordinate to groups" (Origin, 1st ed., p. 412).  The phrase is Darwin's;
   the formalization is mine.

2. Concrete rows of Liber 777, Col. XXXVIII "Animals, Real and Imaginary"
   (first edition, 1909, p. 10 of the Table), restricted to real,
   non-human animals, are NOT laminar: Rows 25 and 27 share only the Horse,
   Rows 24 and 27 share only the Wolf.

3. A toy descent tree over the same animals IS laminar.  The only clade of
   the toy tree that contains Row 24 is the root, and every clade that
   contains Row 29 (Fish, Dolphin) contains all of Vertebrata and is not
   Tetrapoda or Mammalia: descent joins what those rows join only at the
   base of a large group.

## What it does not check

* Darwin's general theorem (groups made by descent from a common tree are
  nested or disjoint) is NOT proved here.  It is Darwin's
  DarwinLectures.clades_nested_or_disjoint (https://github.com/drewarrowood/darwin-aristotle-lectures/blob/main/lean/Clades.lean);
  this file only states the property locally and checks it on
  two small, explicit families.
* That the toy tree is the true phylogeny.  It is a coarse list of groupings
  typed by me (Lecture 01 says so); Lean checks only that the list I typed is
  laminar.  A wrong tree could be laminar too.
* That Liber 777 claims lineage.  It does not; its rows are symbolic
  correspondences.  The check shows only that such rows do not have the
  nested-or-disjoint shape that descent produces.
* Animals as printed that are mythical or human (Phoenix, Centaur,
  Hippogriff, Sphinx, Iynx, Hermaphrodite, Man, Woman, Child, God, Unicorn,
  Basilisk, Dragon) are left out; "Fish" is read as one generic ray-finned
  fish, and the composite "Eagle-snake-scorpion" (line 23) is left out.
-/

namespace TwoTrees

/-- Real, non-human animals named in Liber 777 Col. XXXVIII (1909), plus nothing else. -/
inductive Animal
  | lion | jackal | elephant | eagle | swallow | ibis | ape | dog | sparrow | dove
  | swan | ram | owl | bull | magpie | crab | turtle | scorpion | beetle | lobster
  | crayfish | wolf | horse | bear | goat | ass | peacock | fish | dolphin
  | sparrowhawk | crocodile
  deriving DecidableEq

open Animal

/-- Any two groups are disjoint, or one contains the other. -/
def Laminar (F : List (Finset Animal)) : Prop :=
  ∀ A ∈ F, ∀ B ∈ F, Disjoint A B ∨ A ⊆ B ∨ B ⊆ A

instance (F : List (Finset Animal)) : Decidable (Laminar F) := by
  unfold Laminar; infer_instance

/-! ## Liber 777 rows (Key Scale line numbers; Col. XXXVIII, 1909 table p. 10) -/

/-- line 6: "Phoenix, Lion, Child" (Phoenix, Child omitted) -/
def row06 : Finset Animal := {lion}
/-- line 8: "Hermaphrodite, Jackal" (Hermaphrodite omitted) -/
def row08 : Finset Animal := {jackal}
/-- line 9: "Elephant" -/
def row09 : Finset Animal := {elephant}
/-- line 11: "Eagle or Man (Cherub of Air)" (Man omitted) -/
def row11 : Finset Animal := {eagle}
/-- line 12: "Swallow, Ibis, Ape" -/
def row12 : Finset Animal := {swallow, ibis, ape}
/-- line 13: "Dog" -/
def row13 : Finset Animal := {dog}
/-- line 14: "Sparrow, Dove, Swan" -/
def row14 : Finset Animal := {sparrow, dove, swan}
/-- line 15: "Ram, Owl" -/
def row15 : Finset Animal := {ram, owl}
/-- line 16: "Bull (Cherub of Earth)" -/
def row16 : Finset Animal := {bull}
/-- line 17: "Magpie, Hybrids" (Hybrids omitted) -/
def row17 : Finset Animal := {magpie}
/-- line 18: "Crab, Turtle, Sphinx" (Sphinx omitted) -/
def row18 : Finset Animal := {crab, turtle}
/-- line 19: "Lion (Cherub of Fire)" -/
def row19 : Finset Animal := {lion}
/-- line 21: "Eagle" -/
def row21 : Finset Animal := {eagle}
/-- line 22: "Elephant" -/
def row22 : Finset Animal := {elephant}
/-- line 24: "Scorpion, Beetle, Lobster or Crayfish, Wolf" -/
def row24 : Finset Animal := {scorpion, beetle, lobster, crayfish, wolf}
/-- line 25: "Centaur, Horse, Hippogriff, Dog" (Centaur, Hippogriff omitted) -/
def row25 : Finset Animal := {horse, dog}
/-- line 26: "Goat, Ass" -/
def row26 : Finset Animal := {goat, ass}
/-- line 27: "Horse, Bear, Wolf" -/
def row27 : Finset Animal := {horse, bear, wolf}
/-- line 28: "Man or Eagle (Cherub of Air), Peacock" (Man omitted) -/
def row28 : Finset Animal := {eagle, peacock}
/-- line 29: "Fish, Dolphin" -/
def row29 : Finset Animal := {fish, dolphin}
/-- line 30: "Lion, Sparrowhawk" -/
def row30 : Finset Animal := {lion, sparrowhawk}
/-- line 31: "Lion (Cherub of Fire)" -/
def row31 : Finset Animal := {lion}
/-- line 32: "Crocodile" -/
def row32 : Finset Animal := {crocodile}
/-- line 32 bis: "Bull (Cherub of Earth)" -/
def row32bis : Finset Animal := {bull}

/-- The whole animal column as printed, restricted as described above. -/
def column38 : List (Finset Animal) :=
  [row06, row08, row09, row11, row12, row13, row14, row15, row16, row17, row18,
   row19, row21, row22, row24, row25, row26, row27, row28, row29, row30, row31,
   row32, row32bis]

/-! ## Two concrete overlaps -/

/-- Rows 25 and 27 share exactly the Horse. -/
theorem rows25_27_share_horse : row25 ∩ row27 = {horse} := by decide

/-- Neither of rows 25, 27 contains the other, and they are not disjoint. -/
theorem rows25_27_not_laminar : ¬ Laminar [row25, row27] := by decide

/-- Rows 24 and 27 share exactly the Wolf. -/
theorem rows24_27_share_wolf : row24 ∩ row27 = {wolf} := by decide

theorem rows24_27_not_laminar : ¬ Laminar [row24, row27] := by decide

/-- The explicit witness for rows 25 and 27: not disjoint, no containment either way. -/
theorem rows25_27_witness :
    ¬ Disjoint row25 row27 ∧ ¬ row25 ⊆ row27 ∧ ¬ row27 ⊆ row25 := by decide

/-- The column of animal rows, taken as groups, is not laminar. -/
theorem column38_not_laminar : ¬ Laminar column38 := by decide

/-! ## A toy descent tree over the same animals

Coarse groupings typed by me, one Finset per named clade; not copied from a
published phylogeny and not Darwin's lettered diagram (that diagram has
abstract species A to L).  The root lists every animal in the file; vertebrata, tetrapoda and archosauria
are typed out in full (no set difference), so `decide` can compute them.
-/

def animalia : Finset Animal :=
  {lion, jackal, elephant, eagle, swallow, ibis, ape, dog, sparrow, dove,
   swan, ram, owl, bull, magpie, crab, turtle, scorpion, beetle, lobster,
   crayfish, wolf, horse, bear, goat, ass, peacock, fish, dolphin,
   sparrowhawk, crocodile}
def arthropoda : Finset Animal := {scorpion, beetle, lobster, crayfish, crab}
def crustacea : Finset Animal := {lobster, crayfish, crab}
def vertebrata : Finset Animal :=
  {lion, jackal, elephant, eagle, swallow, ibis, ape, dog, sparrow, dove,
   swan, ram, owl, bull, magpie, turtle, wolf, horse, bear, goat, ass,
   peacock, fish, dolphin, sparrowhawk, crocodile}
def rayFinned : Finset Animal := {fish}
def tetrapoda : Finset Animal :=
  {lion, jackal, elephant, eagle, swallow, ibis, ape, dog, sparrow, dove,
   swan, ram, owl, bull, magpie, turtle, wolf, horse, bear, goat, ass,
   peacock, dolphin, sparrowhawk, crocodile}
def mammalia : Finset Animal :=
  {lion, jackal, elephant, ape, dog, ram, bull, wolf, horse, bear, goat, ass, dolphin}
def carnivora : Finset Animal := {lion, jackal, dog, wolf, bear}
def canidae : Finset Animal := {jackal, dog, wolf}
def cetartiodactyla : Finset Animal := {dolphin, ram, bull, goat}
def perissodactyla : Finset Animal := {horse, ass}
def sauropsida : Finset Animal :=
  {turtle, crocodile, eagle, swallow, ibis, sparrow, dove, swan, owl, magpie,
   peacock, sparrowhawk}
def archosauria : Finset Animal :=
  {crocodile, eagle, swallow, ibis, sparrow, dove, swan, owl, magpie,
   peacock, sparrowhawk}
def aves : Finset Animal :=
  {eagle, swallow, ibis, sparrow, dove, swan, owl, magpie, peacock, sparrowhawk}
def accipitriformes : Finset Animal := {eagle, sparrowhawk}
def passeriformes : Finset Animal := {swallow, sparrow, magpie}

def toyTree : List (Finset Animal) :=
  [animalia, arthropoda, crustacea, vertebrata, rayFinned, tetrapoda, mammalia,
   carnivora, canidae, cetartiodactyla, perissodactyla, sauropsida, archosauria,
   aves, accipitriformes, passeriformes]

/-- The toy descent tree is laminar. -/
theorem toyTree_laminar : Laminar toyTree := by decide

/-- Every animal of the file lies in the root. -/
theorem toyTree_root_covers : ∀ a : Animal, a ∈ animalia := by
  intro a; cases a <;> decide

/-- The only clade of the toy tree containing Row 24 (Scorpion, Beetle, Lobster,
Crayfish, Wolf) is the root: descent separates what the row joins. -/
theorem row24_only_in_root : ∀ c ∈ toyTree, row24 ⊆ c → c = animalia := by decide

/-- Row 29 (Fish, Dolphin): every clade of the toy tree containing it contains all of
Vertebrata, and it is inside neither Tetrapoda nor Mammalia. -/
theorem row29_spans_vertebrata :
    (∀ c ∈ toyTree, row29 ⊆ c → vertebrata ⊆ c) ∧ ¬ row29 ⊆ tetrapoda ∧ ¬ row29 ⊆ mammalia := by
  decide

/-- Row 27 (Horse, Bear, Wolf) is not inside Carnivora and not inside Perissodactyla. -/
theorem row27_in_mammalia_not_carnivora :
    row27 ⊆ mammalia ∧ ¬ row27 ⊆ carnivora ∧ ¬ row27 ⊆ perissodactyla := by decide

/-- In the toy tree the Dolphin's smallest clade among these animals is
Cetartiodactyla, which has no Fish in it and no Dog. -/
theorem dolphin_clade :
    dolphin ∈ cetartiodactyla ∧ fish ∉ cetartiodactyla ∧ dog ∉ cetartiodactyla := by decide

end TwoTrees

#print axioms TwoTrees.rows25_27_share_horse
#print axioms TwoTrees.rows25_27_not_laminar
#print axioms TwoTrees.rows24_27_share_wolf
#print axioms TwoTrees.rows24_27_not_laminar
#print axioms TwoTrees.rows25_27_witness
#print axioms TwoTrees.column38_not_laminar
#print axioms TwoTrees.toyTree_laminar
#print axioms TwoTrees.toyTree_root_covers
#print axioms TwoTrees.row24_only_in_root
#print axioms TwoTrees.row29_spans_vertebrata
#print axioms TwoTrees.row27_in_mammalia_not_carnivora
#print axioms TwoTrees.dolphin_clade
