# TenderAI 📄🤖

**TenderAI** is an AI-powered tender document generator built with FastAPI and OpenAI's GPT models. It automates the creation of professional tender documents, supports batch processing from CSV files, and provides both a REST API and CLI tools for flexibility.

---

## 🌟 Features

- **AI-Powered Generation**: Uses OpenAI GPT-3.5-turbo to generate professional tender documents
- **REST API**: FastAPI-based API for integration with other systems
- **Interactive CLI**: User-friendly command-line interface for single tender generation
- **Batch Processing**: Generate multiple tenders from CSV files with error handling and retry logic
- **Excel Support**: Process tender requests from Excel/CSV files
- **Automatic File Saving**: All generated tenders are saved with timestamps
- **Error Resilience**: Includes mock mode fallback when API is unavailable
- **Logging**: Batch processing with detailed success/failure logging

---

## 🏗️ Project Structure

```
TenderAI/
├── app/
│   ├── __init__.py
│   └── main.py                           # FastAPI application
├── generate_tender.py                    # Interactive CLI for single tender
├── generate_batch_tenders.py             # Batch processing from CSV
├── generate_batch_tenders_excel.py       # Advanced batch processing with retry logic
├── tenders.csv                           # Sample tender data
├── generated_tenders/                    # Output directory for generated tenders
├── requirements.txt                      # Python dependencies
├── .env                                  # Environment variables (not tracked)
└── README.md                             # This file
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key (get one at [platform.openai.com](https://platform.openai.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/TenderAI.git
   cd TenderAI
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

---

## 💻 Usage

### 1. Start the API Server

```bash
uvicorn app.main:app --reload --port 9000
```

The API will be available at `http://127.0.0.1:9000`

- **API Documentation**: [http://127.0.0.1:9000/docs](http://127.0.0.1:9000/docs)
- **Health Check**: [http://127.0.0.1:9000/ping](http://127.0.0.1:9000/ping)

### 2. Generate a Single Tender (Interactive)

Run the interactive CLI tool:

```bash
python generate_tender.py
```

You'll be prompted to enter:
- Tender title
- Description
- Requirements
- Deadline

### 3. Batch Generate Tenders from CSV

**Basic batch processing:**
```bash
python generate_batch_tenders.py
```

**Advanced batch processing with retry logic:**
```bash
python generate_batch_tenders_excel.py
```

Both scripts read from `tenders.csv` and generate tender documents in the `generated_tenders/` folder.

---

## 📋 CSV Format

Your `tenders.csv` file should have the following columns:

```csv
title,description,requirements,deadline
Supply of Office Furniture,Procurement of ergonomic office furniture,Chairs and desks for 50 employees,2026-02-15
IT Equipment Procurement,Purchase of computers and accessories,Laptops and monitors,2026-03-01
```

---

## 🔌 API Reference

### Endpoints

#### `GET /`
Returns a welcome message.

**Response:**
```json
{
  "message": "Hello, Tender AI is running!"
}
```

#### `GET /ping`
Health check endpoint.

**Response:**
```json
{
  "status": "alive"
}
```

#### `POST /generate-tender`
Generate a tender document.

**Request Body:**
```json
{
  "title": "Supply of Office Furniture",
  "description": "Procurement of ergonomic office furniture",
  "requirements": "Chairs and desks for 50 employees",
  "deadline": "2026-02-15"
}
```

**Response:**
```json
{
  "tender": "Generated tender document text...",
  "saved_file": "generated_tenders/Supply_of_Office_Furniture_20260107182359.txt"
}
```

---

## 🛠️ Technologies Used

- **[FastAPI](https://fastapi.tiangolo.com/)**: Modern web framework for building APIs
- **[OpenAI API](https://openai.com/api/)**: GPT-3.5-turbo for AI-powered tender generation
- **[Uvicorn](https://www.uvicorn.org/)**: ASGI server for running FastAPI
- **[Pydantic](https://pydantic-docs.helpmanual.io/)**: Data validation
- **[Pandas](https://pandas.pydata.org/)**: Excel/CSV data processing
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)**: Environment variable management

---

## 🔒 Security Notes

- **Never commit your `.env` file** - it contains sensitive API keys
- The `.gitignore` file is configured to exclude `.env` files automatically
- Keep your OpenAI API key secure and rotate it if compromised

---

## 📊 Error Handling

- **Mock Mode**: If OpenAI API is unavailable, the system automatically generates mock tenders
- **Retry Logic**: `generate_batch_tenders_excel.py` includes retry logic (up to 3 attempts per tender)
- **Logging**: Batch operations log results to `batch_log.csv`

---

## 🧪 Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --port 9000
```

The `--reload` flag enables auto-restart on code changes.

### Testing the API

Use the interactive Swagger UI at [http://127.0.0.1:9000/docs](http://127.0.0.1:9000/docs) or use curl:

```bash
curl -X POST "http://127.0.0.1:9000/generate-tender" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Tender",
    "description": "Test description",
    "requirements": "Test requirements",
    "deadline": "2026-12-31"
  }'
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

Created with ❤️ by Mungai

---

## 🙏 Acknowledgments

- OpenAI for providing the GPT API
- FastAPI team for the excellent framework
- The Python community for amazing tools and libraries

---

## 📞 Support

For issues or questions, please open an issue on GitHub or contact the maintainer.

---

**Happy Tender Generating! 🚀**
