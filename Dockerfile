
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Download required NLTK resources
RUN python -m nltk.downloader punkt punkt_tab vader_lexicon averaged_perceptron_tagger averaged_perceptron_tagger_eng stopwords wordnet

COPY . .

EXPOSE 8080

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]

