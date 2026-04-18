def build_prompt(function_info: dict) -> str:
    # Define a function that accepts the dictionary produced by analyze_function.
    module_name = function_info.get("module", "math_utils")
    # Get the module name from input if present, otherwise default to math_utils.
    function_name = function_info["name"]
    # Read the target function name (required field in function_info).
    source_code = function_info["source_code"]
    # Read the full source code string for the target function.
    args_list = function_info.get("args", [])
    # Read argument metadata, defaulting to an empty list if it is missing.
    return_type = function_info.get("return_type")
    # Read the return type annotation (can be None if not provided).
    docstring = function_info.get("docstring")
    # Read the function docstring (can be None if the function has no docstring).

    formatted_args = []
    # Create a list that will hold human-readable argument lines.
    for arg in args_list:
        # Loop through each argument dictionary from analyze_function.
        arg_name = arg.get("name", "unknown")
        # Read the argument name, using a fallback only for safety.
        arg_type = arg.get("type")
        # Read the argument type annotation, which may be None.
        display_type = arg_type if arg_type is not None else "None"
        # Convert missing type information into a readable placeholder string.
        formatted_args.append(f"- {arg_name}: {display_type}")
        # Add one formatted bullet line for this argument.

    args_block = "\n".join(formatted_args) if formatted_args else "- (no args)"
    # Join all argument lines into one block, or show a no-args placeholder.
    return_type_text = return_type if return_type is not None else "None"
    # Convert missing return type into a readable placeholder string.

    docstring_block = (
        f"Docstring:\n{docstring}" if docstring else "Docstring:\n(None)"
    )
    # Include the docstring text if available, otherwise include a clear placeholder.

    prompt = (
        f"You are generating pytest tests for a Python function.\n\n"
        f"Target import line:\n"
        f"from {module_name} import {function_name}\n\n"
        f"Function source code:\n"
        f"{source_code}\n\n"
        f"Function arguments (name and type):\n"
        f"{args_block}\n\n"
        f"Return type:\n"
        f"{return_type_text}\n\n"
        f"{docstring_block}\n\n"
        f"Instructions (follow exactly):\n"
        f"- Write a complete pytest test file for this function\n"
        f"- Start the file with: from {module_name} import {function_name}  (use the actual module and function name)\n"
        f"- Write happy path tests first (normal inputs that should work)\n"
        f"- Write edge case tests second: test with None, empty list, zero, negative numbers, wrong types\n"
        f"- Write pytest.raises tests for every exception mentioned in the docstring\n"
        f"- Every assertion must have an exact expected value - never write: assert result is not None\n"
        f"- Do not add any explanation or markdown - only return valid Python code\n"
    )
    # Build the final single prompt string with all required fields and exact instructions.

    return prompt
    # Return the completed prompt string to the caller.


if __name__ == "__main__":
    # Run this block only when this file is executed directly.
    sample_function_info = {
        # Build sample input that matches the dictionary shape from analyze_function.
        "module": "math_utils",
        # Provide the module name so the import line is fully accurate.
        "name": "add",
        # Provide the function name used in the import and instructions.
        "args": [{"name": "a", "type": "int"}, {"name": "b", "type": "int"}],
        # Provide example argument names and type annotations.
        "return_type": "int",
        # Provide the example return type annotation.
        "docstring": "Return the sum of two integers.",
        # Provide the example docstring text.
        "source_code": "def add(a: int, b: int) -> int:\n    return a + b",
        # Provide example function source code exactly as a string.
    }
    # End the sample input dictionary definition.

    final_prompt = build_prompt(sample_function_info)
    # Build the final prompt string from the sample function metadata.
    print(final_prompt)
    # Print the final prompt string so you can inspect the exact output.
