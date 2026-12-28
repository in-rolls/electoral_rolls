## Karnataka Electoral Rolls

Each row identifies one assembly constituency and part. The CSVs list the following counts.

| Year | Parts | Distinct PDF filenames | Literal `null` |
| --- | ---: | ---: | ---: |
| 2015 | 46,549 | 46,548 | 1 |
| 2016 | 46,549 | 46,547 | 2 |
| 2017 | 46,549 | 46,549 | 0 |
| 2018 | 48,409 | 48,408 | 1 |

Earlier file totals exceeded these filename counts by three each year. The CSVs alone cannot establish how many readable PDFs are in storage. The 2015 header now follows the same column order as the other years. All data rows are unchanged.

### Scripts

For each of the years 2015--2018, we wrote a python script (the scripts don't differ by much) that did two things:

1. Created a CSV file (encoded in UTF-8) with the following columns: `district_no, district_name, ac_no, ac_name, part_no, polling_station_name, filename`. The scripts write `null` for a non-200 response. A filename means a file already existed or a response with status 200 was saved. The scripts do not check PDF contents.

2. Downloaded all the PDFs to a local folder `karnataka_20XX`

Links to the scripts:

* [karnataka_2018.py](karnataka_2018.py) iterates through the 2018 final electoral rolls posted at http://ceokarnataka.kar.nic.in/FinalRoll-2018/Dist_List.aspx
* [karnataka_2017.py](karnataka_2017.py) iterates over the 2017 final electoral rolls posted at http://ceokarnataka.kar.nic.in/FinalRoll-2017/
* [karnataka_2016.py](karnataka_2016.py) iterates over the 2016 final electoral rolls posted at http://ceokarnataka.kar.nic.in/FinalRoll_2016/
* [karnataka_2015.py](karnataka_2015.py) iterates over the 2015 final electoral rolls posted at http://ceokarnataka.kar.nic.in/FinalRoll_2015/

Links to the CSVs:

* [karnataka_2018.csv](karnataka_2018.csv) 
* [karnataka_2017.csv](karnataka_2017.csv) 
* [karnataka_2016.csv](karnataka_2016.csv) 
* [karnataka_2015.csv](karnataka_2015.csv)

### Running the Scripts

```
pip install -r requirements.txt
python karnataka_2018.py
```
