import os
import random
import pandas as pd

def load_csv_files(csv_path):
    # Loads a CSV file into a pandas DataFrame
    df = pd.read_csv(csv_path, encoding="latin1")
    return df

def csv_row_to_text(row, columns):
    # Converts a single row of the CSV into a structured text block
    game = row['Game'] if 'Game' in columns else "N/A"
    date = row['Date'] if 'Date' in columns else "N/A"
    player = row['Name'] if 'Name' in columns else "N/A"
    position = row['Pos.'] if 'Pos.' in columns else "N/A"
    number = row['#'] if '#' in columns else "N/A"
    goals = row['G'] if 'G' in columns else "N/A"
    assists = row['A'] if 'A' in columns else "N/A"
    points = row['PTS'] if 'PTS' in columns else "N/A"
    notes = row['Notes'] if 'Notes' in columns else ""
    text = f"""
Game: {game}
Date: {date}
Player: {player}
Position: {position}
Number: {number}
Stats:
Goals: {goals}
Assists: {assists}
Points: {points}
Notes: {notes}
""".strip()
    return text

def chunk_csv_data(df):
    # Converts each row of the CSV into a small searchable chunk (text + metadata (source, chunk_id))
    chunked_data = []
    columns = df.columns
    for i, row in df.iterrows():
        text = csv_row_to_text(row, columns)
        chunked_data.append({
            "text": text,
            "source": "stats_table",
            "chunk_id": i
        })
    return chunked_data

def load_and_chunk_csv(csv_path):
    # Wrapper function to load + chunk CSV data
    df = load_csv_files(csv_path)
    chunked_data = chunk_csv_data(df)
    return chunked_data

if __name__ == "__main__":
    # Path to CSV file
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file_path = os.path.join(base_dir, "StatsTableData", "StatsTableData.csv")
    # Load CSV
    df = load_csv_files(csv_file_path)
    print("Loaded rows:", len(df))
    # Chunk data
    chunks = chunk_csv_data(df)
    print("Total chunks created:", len(chunks))
    # Print a sample chunk
    if len(chunks) > 0:
        print("\nSample chunk:\n")
        print(random.choice(chunks)["text"])