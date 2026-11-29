module

public import Mathlib.CategoryTheory.NatTrans

@[expose] public section
namespace Catalog.Categorical

open CategoryTheory
universe u v w x

abbrev CategoryModel (C : Type u) := CategoryTheory.Category.{v} C

abbrev FunctorModel (C : Type u) (D : Type w) [Category.{v} C] [Category.{x} D] :=
  CategoryTheory.Functor C D

abbrev TransformationModel {C : Type u} {D : Type w} [Category.{v} C] [Category.{x} D]
    (F G : C ⥤ D) := CategoryTheory.NatTrans F G

abbrev typeCategory : Category.{u} (Type u) where
  Hom A B := A → B
  id _ := id
  comp f g := g ∘ f

attribute [local instance] typeCategory

def sequenceFunctor : Type u ⥤ Type u where
  obj := List
  map := List.map
  map_id _ := funext fun xs => List.map_id xs
  map_comp f g := funext fun xs => (List.map_map (f := f) (g := g) (l := xs)).symm

def reverseTransformation : NatTrans sequenceFunctor.{u} sequenceFunctor where
  app _ := List.reverse
  naturality _ _ f := funext fun xs => (List.map_reverse (f := f) (l := xs)).symm

theorem functionCategoryLaws {A B C D : Type u} (f : A → B) (g : B → C) (h : C → D) :
    f ∘ id = f ∧ id ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f := ⟨rfl, rfl, rfl⟩

theorem sequenceMapLaws {A B C : Type u} (f : A → B) (g : B → C) (xs : List A) :
    xs.map id = xs ∧ xs.map (g ∘ f) = (xs.map f).map g :=
  ⟨List.map_id xs, List.map_map.symm⟩

theorem reverseNaturality {A B : Type u} (f : A → B) (xs : List A) :
    (xs.map f).reverse = xs.reverse.map f := by
  exact congrFun (reverseTransformation.naturality f) xs

end Catalog.Categorical
