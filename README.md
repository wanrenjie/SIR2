# SIR² reflection removal datasets

[Project page](https://wanrenjie.github.io/sir2/) · [Download the datasets](https://github.com/wanrenjie/SIR2/releases/tag/datasets-v1)

This repository hosts the archived dataset releases for **Benchmarking Single-Image Reflection Removal Algorithms** and related work by Renjie Wan and collaborators.

| Archive | Contents |
| --- | --- |
| SIR2.zip | ICCV 2017 benchmark. Extract the Postcard, Solid Object and Wild Scene ZIPs inside. |
| SIR2plus_V1.zip | TPAMI benchmark, April 2022 release. Includes resized images, original indoor images, outdoor, in-the-wild and obscure glass scenes. |
| RID.zip | 3,099 reflection photographs for CoRRN, captured with a black sheet behind glass. |
| ColoredDataset.zip | CID for Background Scene Recovery from an Image Looking through Colored Glass. Contains the original and resized images in two RAR archives. |
| supplementarymaterial.pdf | Benchmark results for outdoor, in-the-wild and indoor scenes. |

## Download and extract

Use the assets under [Releases](https://github.com/wanrenjie/SIR2/releases/tag/datasets-v1). The automatically generated source archives only contain repository files.

For a split archive, save **all numbered parts** of that dataset in the same directory. Open the .001 file with 7-Zip to extract. Alternatively, join the parts in numerical order with the script in this repository before unzipping. The joined ZIP is byte-for-byte identical to the original.

Please see the [project page](https://wanrenjie.github.io/sir2/#citations) for citations. Follow the research use instructions in the original archives.

### Automatic download

With Python 3.8 or newer, run these commands from a directory with enough free space.

~~~sh
git clone https://github.com/wanrenjie/SIR2.git
cd SIR2
python download.py sir2
python download.py sir2plus
python download.py rid
python download.py cid
python download.py supplement
~~~

Run only the commands for the datasets you need. Each command downloads missing files, checks their SHA-256 hashes against [SHA256SUMS](SHA256SUMS), and joins split files automatically. To join files you have already downloaded, put all parts in the current directory and run, for example, **python download.py --offline sir2plus**.

The script keeps the numbered parts. Allow space for both the parts and the joined ZIP before extraction. Once the ZIP passes verification, you can remove the numbered parts.
