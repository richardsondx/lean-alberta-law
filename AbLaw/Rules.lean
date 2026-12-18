namespace AbLaw.Rules

structure Source where
  instrument : String
  context : String
  sectionId : String
  evidenceHash : String

structure Rule (Facts : Type) where
  source : Source
  applies : Facts → Prop
  exception : Facts → Prop
  outcome : Facts → Prop

def Rule.holds {Facts : Type} (r : Rule Facts) (x : Facts) : Prop :=
  r.applies x ∧ ¬ r.exception x → r.outcome x

def pilot : Source := ⟨"A-14", "body", "0.1", "4302b2c9a8f564dfc88ff7975d3e921c040265b28441719385734e041d90a2de"⟩
example : pilot.sectionId = "0.1" := rfl
end AbLaw.Rules
