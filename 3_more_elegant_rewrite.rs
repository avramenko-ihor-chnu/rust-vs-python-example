fn latex_to_typst_with_arguments(latex_formula: &str) -> Result<String, MyAppError> {
    let (arg1, arg2, formula_type) = deserialize_latex_formula(latex_formula)
        .map_err(|_| MyAppError::LatexDesserelizationIssue)?;

    let typst_formula_type = LATEX_TO_TYPST_SYNTAX_CONVERT_DICT
        .get(&formula_type)
        .ok_or(MyAppError::TypstAlternativeUnimplemented)?;

    Ok(serialize_typst_formula(arg1, arg2, typst_formula_type))
}
