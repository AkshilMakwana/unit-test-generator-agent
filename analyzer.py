import ast  # Import Python's Abstract Syntax Tree library for parsing code.


def analyze_function(file_path: str, function_name: str) -> dict:
    # Define a function that accepts a file path and a target function name.
    with open(file_path, "r", encoding="utf-8") as file:
        # Open the target Python file in read mode with UTF-8 encoding.
        source = file.read()
        # Read the full source code from the file into a string.

    tree = ast.parse(source)
    # Parse the source code string into an AST tree structure.

    for node in ast.walk(tree):
        # Walk through every node in the AST so we can find function definitions.
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            # Check whether this node is a function definition with the requested name.
            args_info = []
            # Create a list to hold dictionaries describing each argument.

            for arg in node.args.args:
                # Loop over all positional arguments in the target function.
                arg_type = (
                    ast.unparse(arg.annotation) if arg.annotation is not None else None
                )
                # Convert the argument annotation AST node to source text, or None if missing.
                args_info.append({"name": arg.arg, "type": arg_type})
                # Store each argument's name and type in the output list.

            return_type = (
                ast.unparse(node.returns) if node.returns is not None else None
            )
            # Convert the return annotation AST node to source text, or None if missing.

            docstring = ast.get_docstring(node)
            # Extract the function's docstring, or None if no docstring is present.

            source_code = ast.get_source_segment(source, node)
            # Extract the exact original source text for this function from the file.

            return {
                # Return a dictionary matching the requested output structure.
                "name": node.name,
                # Include the detected function name.
                "args": args_info,
                # Include all argument names and their type annotations.
                "return_type": return_type,
                # Include the return type annotation.
                "docstring": docstring,
                # Include the extracted docstring text.
                "source_code": source_code,
                # Include the full source code for the function definition.
            }

    raise ValueError("Function not found")
    # Raise the required error if no function with the requested name exists.


if __name__ == "__main__":
    # Run this block only when executing analyzer.py directly.
    result = analyze_function("math_utils.py", "add")
    # Analyze the add function inside math_utils.py.
    print(result)
    # Print the resulting dictionary to the console.