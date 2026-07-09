# Autonomous Insurance Claims Processing Agent

## Project Overview

This project reads an insurance FNOL (First Notice of Loss) document and extracts the required information using AI. It checks if any mandatory fields are missing, applies the routing rules, and generates the output in JSON format.

## Technologies Used

- Python
- LangChain
- Groq
- PyPDF
- python-dotenv

## Project Structure

```
insurance-claim-agent/
│
├── app.py
├── extractor.py
├── router.py
├── input/
├── output/
├── requirements.txt
├── README.md
└── .env
```

## Approach

1. Read the FNOL document (TXT or PDF).
2. Use Groq with LangChain to extract the required fields.
3. Check for missing mandatory fields.
4. Apply the routing rules.
5. Generate the final JSON output.

## Routing Rules

- Damage less than ₹25,000 → Fast-track
- Missing mandatory fields → Manual Review
- Description contains "fraud", "staged", or "inconsistent" → Investigation Flag
- Claim Type is "Injury" → Specialist Queue

## How to Run

1. Clone the repository.
2. Create a virtual environment.

```
python -m venv venv
```

3. Activate the virtual environment.

Windows:

```
venv\Scripts\activate
```

4. Install the required packages.

```
pip install -r requirements.txt
```

5. Create a `.env` file and add your Groq API key.

```
GROQ_API_KEY=your_api_key
```

6. Place the FNOL document inside the `input` folder.

7. Run the project.

```
python -m app
```

## Sample Output

The application returns a JSON like this:

```json
{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Estimated damage is below ₹25,000."
}
```