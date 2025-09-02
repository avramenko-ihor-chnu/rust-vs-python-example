fn latex_to_typst_with_arguments(latex_formula: &str) -> String {
    let (
        arg1: int8,
        arg2: int8,
        formula_type: String ) = deserialize_latex_formula(latex_formula).unwrap();
    
    let typst_formula_type: String = LATEX_TO_TYPST_SYNTAX_CONVERT_DICT
        .get(&formula_type)
        .unwrap();
    
    serialize_typst_formula(arg1, arg2, typst_formula_type)
}
