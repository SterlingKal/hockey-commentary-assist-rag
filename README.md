# Hockey Commentary Assist: Retrieval-Augmented Generation System

A lightweight Retrieval-Augmented Generation (RAG) system for querying hockey-related data, combining pregame notes and structured CSV stats using FAISS vector search.

This system was built to support real-time use during play-by-play commentary, allowing quick access to relevant player stats and game context without manually searching through notes or spreadsheets. The project was designed as a personal tool to streamline live hockey commentary by surfacing relevant context instantly during games.

The dataset currently includes pregame notes and statistics from the most recent Georgia Tech games, making it focused on recent, game-specific information.

## Demo

![Demo](assets/demo.gif)

---

## Features

- Semantic search across text notes and structured stats
- FAISS-based vector indexing for fast retrieval
- Cached embeddings and index for quick startup
- Deduplicated retrieval results
- Source-aware output (CSV stats vs pregame notes)
- Simple command-line interface

## Technologies Used

- Python
- FAISS (vector similarity search)
- Sentence Transformers (embeddings)
- PyTorch (model backend)
- Pandas (data processing)

---

## Project Structure

- run_rag.py — main entry point
- ingest_pregame_data.py — loads and chunks text notes
- ingest_stats_table_data.py — loads and chunks CSV stats
- build_similarity_search_index.py — builds embeddings and FAISS index
- create_embeddings.py — generates embeddings using Sentence Transformers
- requirements.txt — Python dependencies
- PregameStandupNotes/ — folder containing text notes
- StatsTableData/StatsTableData.csv — structured stats data
- faiss.index — saved FAISS index (generated)
- chunks.npy — cached chunk metadata (generated)

---

## Pipeline

Raw Notes + CSV → Chunking → Embeddings → FAISS Index → Query Embedding → Top-K Retrieval → Deduplication → Display

## Installation

```bash
git clone https://github.com/SterlingKal/hockey-commentary-assist-rag.git
cd hockey-commentary-assist-rag

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

To run the system:

```bash
python3 run_rag.py
```

Then enter a query when prompted, for example:

```bash
Enter your query: Jack Gawlik stats
```

Other example queries could include "recent game notes" or "players to watch vs Duke"

## Example Output

```bash
Enter your query: Jack Gawlik stats

--- Top Retrieved Evidence ---

[Rank 1]
Score: 0.5182

[Source: CSV Stats Table]
Game: GTvKSUg3
Date: 2/4/26
Player: Jack Gawlik
Position: F
Number: 25
Stats:
Goals: 14
Assists: 12
Points: 26
Notes: 21 yrs; Gilberts, IL; 3rd szn (joined Spring 24); 24-25: 25GP 12G 7A 19P; Last sznÕs leading goal scorer; 8G in 4GP vs KSU (career); Aerospace Engineering
--------------------------------------------------------------------------------
[Rank 2]
Score: 0.5038

[Source: CSV Stats Table]
Game: GTvDUKEg1
Date: 1/30/26
Player: Jack Gawlik
Position: F
Number: 25
Stats:
Goals: 14
Assists: 11
Points: 25
Notes: 21 yrs; Gilberts, IL; 3rd szn (joined Spring 24); 24-25: 25GP 12G 7A 19P; Last sznÕs leading goal scorer; 2G (GWG) 2P vs Princeton; Aerospace Engineering
--------------------------------------------------------------------------------
[Rank 3]
Score: 0.4994

[Source: CSV Stats Table]
Game: GTvDUKEg2
Date: 1/31/26
Player: Jack Gawlik
Position: F
Number: 25
Stats:
Goals: 14
Assists: 12
Points: 26
Notes: 21 yrs; Gilberts, IL; 3rd szn (joined Spring 24); 24-25: 25GP 12G 7A 19P; Last sznÕs leading goal scorer; 2G (GWG) 2P vs Princeton; Aerospace Engineering
--------------------------------------------------------------------------------
[Rank 4]
Score: 0.4897

[Source: Notes - GTvDUKEg1.txt]
ve group:
  - Top 6 consists entirely of graduating seniors
  - Includes Jack (Gawlik)
Players to Watch — Duke:
- Jason Sendek (#14):
  - 10 points in 11 GP
  - Strong clutch performer
  - 6 points in 3 GP at ACC Classic
- Lewis Lapham (#4, Defenseman):
  - 6 goals, 1 assist, 7 points in 11 GP
  - 2 goals in most recent game at App State
Postseason Race:
Georgia Tech:
- Clinched a berth in the
--------------------------------------------------------------------------------
[Rank 5]
Score: 0.4718

[Source: Notes - GTvKSUg3.txt]
ext:
- Since Game 2 of the season series: GT swept Duke last weekend
- KSU last weekend: 5-3 win, then 8-7 OTL at UAH
Head-to-Head:
- GT vs KSU Game 1: 10-4 GT win (tied 1-1 after first period, then Tech pulled away)
- GT vs KSU Game 2: 4-1 KSU win (Gawlik, Shaw, Kravis, Lundberg, Cawston)
Key Players — Georgia Tech:
- Jack Gawlik: 8 goals in 4 games vs KSU in his career
- Joshua Li: assist on g
--------------------------------------------------------------------------------

--- Summary ---

Summary of retrieved context:
1) Game: GTvKSUg3 Date: 2/4/26 Player: Jack Gawlik Position: F Number: 25 Stats: Goals: 14 Assists: 12 Points: 26 Notes: 21 yrs; Gilberts, IL; 3rd szn (j...
2) Game: GTvDUKEg1 Date: 1/30/26 Player: Jack Gawlik Position: F Number: 25 Stats: Goals: 14 Assists: 11 Points: 25 Notes: 21 yrs; Gilberts, IL; 3rd szn ...
3) Game: GTvDUKEg2 Date: 1/31/26 Player: Jack Gawlik Position: F Number: 25 Stats: Goals: 14 Assists: 12 Points: 26 Notes: 21 yrs; Gilberts, IL; 3rd szn ...
4) ve group:   - Top 6 consists entirely of graduating seniors   - Includes Jack (Gawlik)  Players to Watch — Duke: - Jason Sendek (#14):   - 10 points i...
5) ext: - Since Game 2 of the season series: GT swept Duke last weekend - KSU last weekend: 5-3 win, then 8-7 OTL at UAH  Head-to-Head: - GT vs KSU Game ...
```

## Notes

- This system is retrieval-based only (no LLM generation)
- Designed to avoid hallucinations
- Performance depends on chunking and embedding quality
- Rebuild the index if the underlying data changes
- The dataset currently focuses on recent Georgia Tech games

## Future Improvements

- Add LLM-based summarization grounded in retrieved context
- Build a web interface (e.g. React)
- Improve chunking strategies for better context retrieval

## Summary

This project demonstrates a practical RAG pipeline focused on fast, reliable retrieval of hockey-related context to support real-time play-by-play commentary.
