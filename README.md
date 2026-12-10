{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "1ddd454e-8507-42ee-bb03-704a42458071",
   "metadata": {},
   "source": [
    "# SRApper: helper scripts to parse LIMS metadata into NCBI SRA Metadata and Sample Attribute templates\n",
    "\n",
    "## Purpose\n",
    "To conform with FAIR data principles<sup>1</sup>, the Washington Animal Disease Diagnostic Laboratory at Washington State University makes its next generation sequencing data (NGS) publicly available whenever possible upon release by client or other stakeholders. The [NCBI Sequence Read Archive](https://www.ncbi.nlm.nih.gov/sra/docs/) is a massive repository for DNA and RNA sequences obtained from simple and infinitely complex samples including organisms across all taxa, commensal and environmental microbial communities, eDNA, and more. The companion repository, [NCBI Genbank](https://www.ncbi.nlm.nih.gov/genbank/), serves as the host for assembled sequences: partial or complete organismal genomes, metagenome-assembled genomes (MAGs), genes and coding sequences, synthetic sequences, and links to various analysis tools like the [NCBI Blast suite](https://blast.ncbi.nlm.nih.gov/Blast.cgi). \n",
    "\n",
    "Submission to NCBI SRA and Genbank requires careful curation of sample- and library-associated metadata. as these data are often queried to answer downstream epidemiological questions. For traceability, it is essential that the Sample ID in our veterinary laboratory information management system (LIMS) matches the Genbank sequence IDs and the SRA library ID. \n",
    "\n",
    "**SRApper** is a collection of scripts written in Python3 designed to parse metadata from our LIMS report [Core One for Labs](https://www.tracefirst.com/coreone-for-labs) to generate metadata and sample attributes tables which can be directly imported into NCBI during the submission process, streamlining sequence publication turnaround time. Companion script **SR-grabber** searches iteratively through your network storage path to find fastq matching the list of SampleIDs. \n",
    "\n",
    "In our veterinary diagnostic lab, we have a diverse team of subject-matter experts including veterinarians, microbiologists, pathologists and technical staff. For all our research efforts in the NGS section, we have only two bioinformaticians. This means that quite often, the data we receive including filenames and file paths contain whitespaces, special characters, missing data, tyopos, and other coding no-no's. To accompany SRApper I've developed a quick Python3 script, **niceNames** to take Influenza A consensus genomes generated from our in-house CLC Genomics Workbench analysis pipeline, clean up the filenames and fasta headers, and export this data into the Genbank metadata table. In order to facilitate high-throughput uploads to NCBI Genbank, each sequence header must be unique and tie logically back to the LIMS accession number. \n",
    "\n",
    "## Setup\n",
    "Python3  \n",
    "[Biopython](https://biopython.org/wiki/SeqIO) v1.43 or later<sup>2</sup>\n",
    "\n",
    "## Steps, input files, and command line usage\n",
    "1. LIMS report (ask your section manager to download from COFL Analytics) \n",
    "(This script plan might be changed because our LIMS IT personnel just made us a custom report that parses the data from the cases into Genbank submission format, so now we are looking to complete the dataset for upload.) \n",
    "\n",
    "2. Path to raw data </path/to/fastqs/> --> ```SR-grabber.py```\n",
    "Find all fastq associated with SampleIDs and copy into a single directory\n",
    "\n",
    "```\n",
    "python SR-grabber.py SOURCE_DIR KEYWORDS_FILE DEST_DIR [--dry-run]\n",
    "```\n",
    "\n",
    "3. Directory of messy files: Consensus genomes output from CLC Genomics Workbench (>= v.25) --> ```niceNames.py```\n",
    "Clean up filenames and sequence headers, collect all segment sequences into a single fasta file\n",
    "\n",
    "```\n",
    "python niceNames.py SOURCE_DIR KEYWORDS_FILE DEST_DIR [--dry-run]\n",
    "```\n",
    "\n",
    "4. Use Output files submit to NCBI through Submission Dashboard, or using CDC's SeqSender\n",
    "\n",
    "## Output files\n",
    "\n",
    "\n",
    "\n",
    "\n",
    "\n",
    "### Optional:\n",
    "```--sanityCheck``` Use this flag to run pre-submission validation of metadata by SeqSender (https://github.com/CDCgov/seqsender)\n",
    "See github for SeqSender installation and usage guide. \n",
    "\n",
    "### Example Data: \n",
    "To run the example data, clone this repo into your working directory. \n",
    "```\n",
    "python SR-grabber.py $PWD/exampleData testSamples.txt out-test/\n",
    "python niceNames.py $PWD/exampleCns testSamples.txt GB-out-test/\n",
    "```\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1e4cace6-2953-4296-83c2-98f89b45e7f5",
   "metadata": {},
   "source": [
    "### Resources\n",
    "1. Wilkinson, Mark D., et al. \"The FAIR Guiding Principles for scientific data management and stewardship.\" Scientific data 3.1 (2016): 160018.  \n",
    "2. Cock, Peter JA, et al. \"Biopython: freely available Python tools for computational molecular biology and bioinformatics.\" Bioinformatics 25.11 (2009): 1422.  \n",
    "The NCBI Sequence Read Archive: https://www.ncbi.nlm.nih.gov/sra/docs/  \n",
    "NCBI Genbank: https://www.ncbi.nlm.nih.gov/genbank/  \n",
    "NCBI Blast: https://blast.ncbi.nlm.nih.gov/Blast.cgi  \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d2b9bca8-61e3-4185-9afe-b5200e4257fb",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python (My env.bio Kernel)",
   "language": "python",
   "name": "env.bio"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
