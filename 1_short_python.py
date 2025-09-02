# Функція приймає `стрінґ` та повератє `стрінґ`
def latex_to_typst_with_arguments(latex_formula):

    # функція поветає колекцію данних а саме: `ціле число`, `ціле число` та `стрінґ`
    # Я *впевнений*, що дані завжди валідні
    (arg1, arg2, formula_type) = deserialize_latex_formula(latex_formula)
    
    # Я *впевнений*, що альтернатива реалізована
    typst_formula_type = LATEX_TO_TYPST_SYNTAX_CONVERT_DICT[formula_type]
    
    return serialize_typst_formula(arg1, arg2, typst_formula_type)
