import json
from pydantic import BaseModel, Field, ValidationError

class UserProfile(BaseModel):
    name: str
    age: int = Field(ge=18, le=100)
    role: str

def mock_llm_call(attempt: int) -> str:
    if attempt == 1:
        return '{"name": "Ananya", "age": "twenty"}'
    else:
        return '{"name": "Ananya", "age": 21, "role": "AI Intern"}'

def get_valid_output(max_retries: int = 3) -> UserProfile:
    for attempt in range(1, max_retries + 1):
        print(f"Attempt {attempt}: Requesting output from model...")
        raw_response = mock_llm_call(attempt)
        
        try:
            valid_data = UserProfile.model_validate_json(raw_response)
            print("Success! Valid JSON received:")
            return valid_data
        except ValidationError:
            print("Validation failed (bad output rejected): Retrying...\n")
            
    raise RuntimeError("Failed to retrieve valid output after maximum retries.")

if __name__ == "__main__":
    result = get_valid_output()
    print(result.model_dump_json(indent=2))
