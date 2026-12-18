import os
import sys

# Add current script directory to path to import measure_tokens
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    import measure_tokens
except ImportError:
    measure_tokens = None

def validate_vault(vault_path):
    required_files = ["README.md", "NOTES.md", "RESOURCES.md", "PROJECTS.md", "IDEAS.md"]
    errors = []

    if not os.path.exists(vault_path):
        print(f"Error: Vault path '{vault_path}' does not exist.")
        return False

    # 1. Structural Validation
    print("Running vault structure validation...")
    for item in os.listdir(vault_path):
        item_path = os.path.join(vault_path, item)
        if os.path.isdir(item_path):
            for req_file in required_files:
                file_path = os.path.join(item_path, req_file)
                if not os.path.exists(file_path):
                    errors.append(f"Missing '{req_file}' in category '{item}'")

    # 2. Token Budget Validation
    if measure_tokens:
        print("\nRunning token budget audit...")
        # Get workspace root relative to this script
        root_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        warnings = measure_tokens.analyze_system_tokens(root_path)
        if warnings:
            for warning in warnings:
                errors.append(f"Token budget violation: {warning}")

    if errors:
        print("\nVault validation failed. The following errors were found:")
        for error in errors:
            print(f" - {error}")
        return False

    print("\nVault validation passed successfully.")
    return True

if __name__ == "__main__":
    # Assuming run from OpenAgentOS root
    vault_path = os.path.join("Brain", "02_AREAS", "knowledge-vault")
    
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]
        
    success = validate_vault(vault_path)
    sys.exit(0 if success else 1)

