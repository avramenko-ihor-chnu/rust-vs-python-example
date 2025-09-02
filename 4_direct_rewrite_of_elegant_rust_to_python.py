def latex_to_typst_with_arguments(latex_formula):
    try:
        (arg1, arg2, formula_type) = deserialize_latex_formula(latex_formula)
    except:
        raise LatexDeserializationIssue()
    
    if formula_type not in LATEX_TO_TYPST_SYNTAX_CONVERT_DICT:
        raise TypstAlternativeUnimplemented()
    
    typst_formula_type = LATEX_TO_TYPST_SYNTAX_CONVERT_DICT[formula_type]
    return serialize_typst_formula(arg1, arg2, typst_formula_type)
