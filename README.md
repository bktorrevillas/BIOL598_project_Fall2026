# SRApper: helper scripts to parse LIMS metadata into NCBI SRA Metadata and Sample Attribute templates

## Purpose
To conform with FAIR data principles<sup>1</sup>, the Washington Animal Disease Diagnostic Laboratory at Washington State University makes its next generation sequencing data (NGS) publicly available whenever possible upon release by client or other stakeholders. The [NCBI Sequence Read Archive (SRA)](https://www.ncbi.nlm.nih.gov/sra/docs/) is a massive repository for DNA and RNA sequences obtained from simple and infinitely complex samples including organisms across all taxa, commensal and environmental microbial communities, eDNA, and more. The companion repository, [NCBI Genbank](https://www.ncbi.nlm.nih.gov/genbank/), serves as the host for assembled sequences: partial or complete organismal genomes, metagenome-assembled genomes (MAGs), genes and coding sequences, synthetic sequences, and links to various analysis tools like the [NCBI Blast suite](https://blast.ncbi.nlm.nih.gov/Blast.cgi). 

Submission to NCBI SRA and Genbank requires careful curation of sample- and library-associated metadata. as these data are often queried to answer downstream epidemiological questions. For traceability, it is essential that the Sample ID in our veterinary laboratory information management system (LIMS) matches the Genbank sequence IDs and the SRA library ID. 

**SRApper** is a collection of scripts written in Python3 designed to parse metadata from our LIMS report [Core One for Labs](https://www.tracefirst.com/coreone-for-labs) to generate metadata and sample attributes tables which can be directly imported into NCBI during the submission process, streamlining sequence publication turnaround time. Companion script **SR-grabber** searches iteratively through your network storage path to find fastq matching the list of SampleIDs. 

In our veterinary diagnostic lab, we have a diverse team of subject-matter experts including veterinarians, microbiologists, pathologists and technical staff. For all our research efforts in the NGS section, we have only two bioinformaticians. This means that quite often, the data we receive including filenames and file paths contain whitespaces, special characters, missing data, tyopos, and other coding no-no's. To accompany SRApper I've developed a quick Python3 script, **niceNames** to take Influenza A consensus genomes generated from our in-house CLC Genomics Workbench analysis pipeline, clean up the filenames and fasta headers, and export this data into the Genbank metadata table. In order to facilitate high-throughput uploads to NCBI Genbank, each sequence header must be unique and tie logically back to the LIMS accession number. 

<p align="center">
  <img src="https://github.com/bktorrevillas/BIOL598_project_Fall2026/images/DataFlow_Biol589.drawio.png?raw=true" alt="NCBI submission prep workflow diagram with helper python scripts"/>
</p>

## Setup
Python3  
[Biopython](https://biopython.org/wiki/SeqIO) v1.43 or later<sup>2</sup>

## Steps, input files, and command line usage
1. LIMS report (ask your section manager to download from COFL Analytics) 
(This script plan might be changed because our LIMS IT personnel just made us a custom report that parses the data from the cases into Genbank submission format, so now we are looking to complete the dataset for upload.) 

2. Path to raw data </path/to/fastqs/> --> ```SR-grabber.py```
Find all fastq associated with SampleIDs and copy into a single directory

```
python SR-grabber.py SOURCE_DIR KEYWORDS_FILE DEST_DIR [--dry-run]
```

3. Directory of messy files: Consensus genomes output from CLC Genomics Workbench (>= v.25) --> ```niceNames.py```
Clean up filenames and sequence headers, collect all segment sequences into a single fasta file

```
python niceNames.py SOURCE_DIR KEYWORDS_FILE DEST_DIR [--dry-run]
```

4. Use Output files submit to NCBI through Submission Dashboard, or using CDC's SeqSender

## Output files
1. A folder of paired fastq files (R1+R2) matching a list of keyword SampleIDs ready for upload
2. A multi-fasta of all sequences to be uploaded, with clean names matching SampleIDs
3. A metadata table to accompany #2 above for GenBank upload
4. Sample Metadata and Sample Attributes tables to accompany files in #1 above for SRA upload


### Optional: (This flag is under construction)
```--sanityCheck``` Use this flag to run pre-submission validation of #3 and #4 output metadata by SeqSender (https://github.com/CDCgov/seqsender)
See github for SeqSender installation and usage guide. 

### Example Data: 
To run the example data, clone this repo into your working directory. 
```
python niceNames.py exampleMessyNames.csv
python SR-grabber.py $PWD/exampleData exampleCleanNames.csv out-test/
python niceFiles.py --input_dir CLC_cns_files/ --output_dir Clean_cns_files/  # You must have SeqIO installed and loaded in your env to run this script

```

### Resources
1. Wilkinson, Mark D., et al. "The FAIR Guiding Principles for scientific data management and stewardship." Scientific data 3.1 (2016): 160018.  
2. Cock, Peter JA, et al. "Biopython: freely available Python tools for computational molecular biology and bioinformatics." Bioinformatics 25.11 (2009): 1422.  
The NCBI Sequence Read Archive: https://www.ncbi.nlm.nih.gov/sra/docs/  
NCBI Genbank: https://www.ncbi.nlm.nih.gov/genbank/  
NCBI Blast: https://blast.ncbi.nlm.nih.gov/Blast.cgi  
