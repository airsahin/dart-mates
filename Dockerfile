FROM continuumio/miniconda3

WORKDIR /app

COPY environment.yml .

RUN conda env create -f environment.yml

# Activate the environment
RUN echo "conda activate dart_scoreboard" >> ~/.bashrc
SHELL ["/bin/bash", "--login", "-c"]

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
