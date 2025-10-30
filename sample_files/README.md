# Sample Files for CS124H Workshop

This directory contains sample files for testing the AI agents during the workshop.

## Directory Structure

```
sample_files/
├── documents/          # Text documents and reports
│   ├── report1.txt         # Q1 project report
│   ├── report2.txt         # Q2 project report
│   ├── notes.md            # Workshop planning notes
│   └── duplicate_report1.txt  # Duplicate of report1 (for testing)
│
├── images/            # Image files (for future modules)
│   └── [Image files would go here]
│
└── misc/              # Configuration and data files
    ├── data.json           # Workshop data in JSON format
    └── config.yaml         # Configuration file
```

## File Descriptions

### Documents
- **report1.txt**: Q1 2025 project status report
- **report2.txt**: Q2 2025 project status report
- **notes.md**: Workshop planning notes in Markdown format
- **duplicate_report1.txt**: Exact duplicate of report1.txt (for testing duplicate detection)

### Misc
- **data.json**: Workshop metadata and structure in JSON format
- **config.yaml**: Workshop configuration in YAML format

## Usage in Workshop

### Module 2: Utility Agent
Students will use these files to test:
- Listing directory contents
- Reading file contents
- Searching within files
- Getting file metadata

Example queries:
- "What files are in the documents folder?"
- "Read report1.txt"
- "Search for 'Important' in all documents"

### Module 3: Multi-Agent System
Students will use these files to test:
- Finding duplicate files (report1.txt vs duplicate_report1.txt)
- Organizing files by type
- Complex multi-step operations
- Coordinating multiple agents

Example tasks:
- "Find all duplicate files"
- "Summarize all reports"
- "Organize files by type and remove duplicates"

## Adding Your Own Files

Students can add their own files to test the agents:

1. Create new files in appropriate directories
2. Update the agents' working_directory if needed
3. Test with various file types and sizes

**Supported file types:**
- Text files: .txt, .md, .py, .js, .json, .yaml, .yml, .csv
- Images: .jpg, .png (for future modules)

## Safety Notes

- The sample_files directory is isolated from the rest of your system
- File operations are restricted to this directory by default
- Delete operations require explicit confirmation
- Always backup important files before testing delete operations
