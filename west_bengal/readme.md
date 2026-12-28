## West Bengal

URL = http://wbceo.in/DistrictList.aspx

The python script [west_bengal.py](west_bengal.py) iterates over all the districts, all the Assembly Constituencies (ACs) within each district, and all the polling stations within each AC, and does two things:

1) downloads all the pdfs in `wb_pdfs/`: the draft_rolls are saved to `wb_pdfs/draft_rolls/` and the supplementary rolls are saved to `wb_pdfs/supplements/`. (We don't download the maps.) 

2) writes `west_bengal_final.csv` (published as [west_bengal.csv](west_bengal.csv)) with the following fields
`district_name, ac_no, ac_name, part_no, polling_station_name, filename` (each polling station has 2 rows: 1 for draft roll, 1 for supplementary roll)

### Running the Script

```
pip install -r requirements.txt
python west_bengal.py
```

### Data

The CSV lists 154,694 expected paths across 77,347 parts. The script records a path even when a download fails. All 738 entries in [invalid_pdfs.csv](invalid_pdfs.csv) match distinct rows, leaving **153,956 unflagged paths**. The earlier total of 153,962 exceeds that count by six. Verifying the actual number of readable PDFs requires the stored files.

After excluding the listed paths, 76,870 parts retain both files, 216 retain only a supplement and 261 retain neither. The exclusions are concentrated in three assembly constituencies.

| AC | Parts | Drafts flagged | Supplements flagged | Complete unflagged pairs |
| --- | ---: | ---: | ---: | ---: |
| 7 | 311 | 1 | 0 | 310 |
| 22 | 261 | 261 | 261 | 0 |
| 265 | 284 | 215 | 0 | 69 |
