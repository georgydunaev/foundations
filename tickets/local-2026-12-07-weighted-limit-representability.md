# State existence separately from the weighted-limit characterization

**Status** Implemented locally

**Priority** Medium

Reviewed at foundations `bb1f9c7`.

The last paragraph of the “Ends, Coends” subsection describes weighted (co)limits as represented by the displayed ends. Even when the hom-valued end exists in the enriching category, a representing object can fail to exist in the target category. Enrich over Set, let the index be discrete on two objects, use the constant singleton weight, and send the two indices to distinct objects a,b of a discrete two-object target. At either candidate d the set Hom(d,a) × Hom(d,b) is empty. The resulting functor exists but cannot be represented, since Hom(L,L) contains the identity for any proposed L. The dual example has no coproduct.

Present the displayed natural isomorphisms as universal properties conditional on representability. Give the discrete example and one sufficient existence setting or concrete positive example. Keep the end in the enriching category and the representing object in the target category explicit.

The supplementary book now gives the hypothesis and counterexample. [Weighted representability in the end construction](https://ncatlab.org/nlab/show/end)
