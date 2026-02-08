# Sports Event Validation & Sentiment Analysis Tool

## Overview
The Sports Event Validation & Sentiment Analysis Tool is a Python-based application designed to ensure the quality, correctness, and consistency of sports event data, while also providing AI-driven sentiment insights from textual inputs.

The project combines specification-driven data validation, automated QA workflows, and AI-assisted sentiment analysis, reflecting real-world systems used in sports analytics, media, and performance platforms.

## Problem Statement
Sports technology platforms depend on accurate event data and contextual insights to power analytics, storytelling, and real-time systems.
Invalid or inconsistent event data can lead to incorrect match analysis, while unstructured text data (such as commentary or fan input) requires intelligent processing to extract meaning.

This project addresses both challenges by:
- Automatically validating structured sports event data
- Applying AI-driven sentiment analysis to textual sports content

## Key Features
- CSV-based sports event validation using specification-driven rules
- Automated detection of missing, invalid, and duplicate events
- Non-blocking validation with detailed error reporting
- AI-based sentiment analysis for sports-related text input
- Clean, lightweight UI for file upload and result visualization
- Clear separation of validation logic and presentation layer

## Validation Rules
The system enforces the following specifications for sports event data:

1. **Event type** must be one of: `goal`, `foul`, `yellow_card`, `red_card`, `substitution`
2. **Event minute** must be within the range 0–120
3. **Goal events** must include a valid `player_id`
4. **Duplicate events** with the same event type, minute, and player are flagged

These rules are modular and can be extended to support additional sports or datasets.

## Sentiment Analysis Module
The sentiment analysis feature allows users to input sports-related text such as:
- Match commentary
- Fan reactions
- Descriptive summaries

The system classifies the sentiment of the text to provide AI-assisted contextual insights, demonstrating practical use of natural language processing in sports applications.

## Application Workflow
1. User uploads a CSV file containing sports match event data
2. The system validates each event against predefined specifications
3. All detected issues are collected and displayed in a structured report
4. Users can input text for sentiment analysis and receive instant AI-driven feedback

## Project Structure
```
sports-event-validation-tool/
├── templates/
│   ├── index.html
│   ├── results.html
│   ├── sentiment.html
│   └── sentiment_results.html
├── app.py
├── validator.py
├── data_loader.py
├── reporter.py
├── sample_events.csv
├── requirements.txt
└── README.md
```

## Technologies Used
- **Python** - Core programming language
- **Flask** - Web framework
- **Hugging Face Transformers** - AI/NLP for sentiment analysis
- **PyTorch** - Deep learning backend
- **CSV** - Data input format
- Automated validation and QA principles

## Installation & Setup

### Prerequisites
- Python 3.6 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/sports-event-validation-tool.git
cd sports-event-validation-tool
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- Transformers (Hugging Face AI models)
- PyTorch (deep learning library)

**Note:** First-time installation may take a few minutes as it downloads the AI model.

### Step 3: Run the Application

#### Web Interface (Recommended)
```bash
python app.py
```

Then open your browser and navigate to:
```
http://127.0.0.1:5000
```

#### Command Line Interface
For CSV validation only:
```bash
python main.py sample_events.csv
```

Or with your own CSV file:
```bash
python main.py path/to/your/events.csv
```

## Usage

### Sentiment Analysis
1. Navigate to the **Sentiment Analysis** tab
2. Enter or paste sports commentary text
3. Click "Analyze Sentiment"
4. View results showing:
   - Overall sentiment (POSITIVE/NEGATIVE)
   - Sentence-by-sentence analysis
   - Confidence scores

## CSV Format

The input CSV must have the following columns:

| Column | Description | Required |
|--------|-------------|----------|
| `event_id` | Unique identifier for the event | Yes |
| `match_id` | Match identifier | Yes |
| `event_type` | Type of event | Yes |
| `player_id` | Player identifier | Required for goals |
| `minute` | Minute when event occurred (0-120) | Yes |

### Example CSV
```csv
event_id,match_id,event_type,player_id,minute
1,M001,goal,P123,15
2,M001,foul,P456,23
3,M001,yellow_card,P789,30
```

## Sample Data
The project includes `sample_events.csv` with test cases demonstrating:
- Valid events
- Invalid event types
- Out-of-range minutes
- Missing player IDs for goals
- Duplicate events

## Use Cases
- Sports data quality assurance
- Pre-validation of event data for analytics pipelines
- QA testing for sports APIs and event feeds
- AI-assisted analysis of sports commentary and fan sentiment

## Learning Outcomes
This project demonstrates:
- Specification-driven engineering and automated QA workflows
- Strong Python fundamentals and data validation logic
- Practical application of AI for sentiment analysis
- Building real-world, production-oriented sports technology systems
- Separation of concerns between logic, validation, and UI

## Future Enhancements
- Real-time sports event stream validation
- Advanced sentiment categorization and confidence scoring
- Configurable validation rules via external files
- Support for multiple languages in sentiment analysis
- Export validation reports to PDF/JSON
- API endpoints for programmatic access

## Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## License
This project is open source and available under the MIT License.

## Contact
For questions or feedback, please email me pranithaa910@gmail.com
<img width="1915" height="844" alt="Screenshot 2026-02-08 114733" src="https://github.com/user-attachments/assets/4d6fe0b7-cc53-4593-980b-47ffa8db77ed" />
<img width="1919" height="824" alt="Screenshot 2026-02-08 115351" src="https://github.com/user-attachments/assets/84de1296-1d06-4755-8c67-ebe33e7cb272" />
<img width="1913" height="824" alt="Screenshot 2026-02-08 115440" src="https://github.com/user-attachments/assets/a8dd5d1d-b6be-445a-94ca-0256fed944e3" />
<img width="1919" height="831" alt="Screenshot 2026-02-08 115457" src="https://github.com/user-attachments/assets/a6c009d4-52a5-42a6-8312-c6e886592f2b" />




