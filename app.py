import streamlit as st
import requests
import re
from tempfile import NamedTemporaryFile
from langchain.document_loaders import PyPDFLoader
from langchain.prompts import PromptTemplate

def generate_text_with_palm2(prompt):
    # Replace 'YOUR_PALM2_API_KEY' with your actual Google Palm 2 API key
    api_key = ''
    endpoint = 'https://api.openai.com/v1/engines/palm-2/completions'

    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {api_key}',
    }

    data = {
        'prompt': prompt,
        'temperature': 0.01,
        'max_tokens': 128,
    }

    response = requests.post(endpoint, json=data, headers=headers)

    try:
        response.raise_for_status()
        result = response.json()

        # Print the result to inspect its structure
        print(result)

        # Adjust the following line based on the actual response structure
        generated_text = result['choices'][0]['text']

        return generated_text

    except requests.exceptions.RequestException as err:
        st.error(f"Error making API request: {err}")
        return None


def extract_entities(text):
    # Example: Extract entities using a simple regular expression
    pattern = r"Invoice Number: (\d+)|Organization: ([\w\s]+)|Address: ([\w\s]+)|Date: (\d{4}-\d{2}-\d{2})"
    matches = re.findall(pattern, text)
    entities = {"Invoice Number": matches[0][0], "Organization": matches[0][1], "Address": matches[0][2], "Date": matches[0][3]}
    return entities


def main():
    st.title("Invoice Entity Extractor:books:")

    uploaded_file = st.sidebar.file_uploader("Upload a PDF file", type="pdf")

    if uploaded_file is not None:
        # Save the uploaded file to a temporary location
        with NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(uploaded_file.read())
            temp_file_path = temp_file.name

        loader = PyPDFLoader(temp_file_path)
        pages = loader.load()

        st.write(f"Number of pages: {len(pages)}")

        for page in pages:
            st.write(page.page_content)

        template = """Extract invoice number, name of organization, address, date, 
            Qty, Rate, Tax, Amount {pages}
        Output: entity: type
        """
        prompt_template = PromptTemplate(input_variables=["pages"], template=template)

        # Generate text using the Google Palm 2 API
        generated_text = generate_text_with_palm2(pages[0].page_content)

        if generated_text is not None:
            st.write("Generated Text:")
            st.write(generated_text)

            # Extract entities from the generated text
            extracted_entities = extract_entities(generated_text)

            st.write("Extracted entities:")
            st.write(extracted_entities)


if __name__ == "__main__":
    main()
