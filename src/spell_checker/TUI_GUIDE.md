# Interactive TUI Guide

The spell checker includes a beautiful interactive TUI (Text User Interface) built with Rich.

## Quick Start

```bash
# Enter Nix environment
nix develop

# Launch interactive TUI
cd ..
python -m spell_checker
```

Or explicitly:
```bash
python -m spell_checker interactive
```

## Features

### 📊 Beautiful Interface
- Color-coded output
- Interactive prompts
- Progress indicators
- Formatted tables
- Clear visual hierarchy

### 🎯 Step-by-Step Workflow

1. **File Selection**
   - Enter path to Excel/CSV file
   - Auto-validation
   - Default to sample data

2. **Column Selection**
   - View all available columns
   - Select specific columns or analyze all
   - Interactive numbered selection

3. **Configuration**
   - Set confidence threshold interactively
   - Real-time validation

4. **Analysis**
   - Live progress indicator
   - Column-by-column analysis
   - Clear status updates

5. **Results Review**
   - Summary table of all findings
   - Interactive suggestion review
   - Algorithm score breakdown

6. **Corrections**
   - Accept suggestions
   - Skip values
   - Mark as correct (ignore)
   - Manual edit
   - Save corrections to JSON

## Screenshots (Text)

### Main Interface
```
╔══════════════════════════════════════════════════════════════╗
║               ✨ Spell Checker ✨                           ║
║   Word proximity analysis for Excel data validation          ║
╚══════════════════════════════════════════════════════════════╝

Step 1: Select input file

Enter path to Excel/CSV file [spell_checker/sample_data.csv]: _
```

### Column Selection
```
┌─────────────────────────────────┐
│     Available Columns           │
├───┬─────────────────────────────┤
│ # │ Column Name                 │
├───┼─────────────────────────────┤
│ 1 │ id                          │
│ 2 │ nome                        │
│ 3 │ cidade                      │
│ 4 │ produto                     │
│ 5 │ quantidade                  │
└───┴─────────────────────────────┘

Select columns (comma-separated numbers, 'all', or 'q'): [all]
```

### Results Summary
```
┌─────────────────────────────────────────────────────┐
│   Found 2 suspicious value(s)                       │
├───┬────────┬──────────┬─────────────┬──────────────┤
│ # │ Column │ Value    │ Occurrences │ Confidence   │
├───┼────────┼──────────┼─────────────┼──────────────┤
│ 1 │ produto│ qeijo    │ 2           │ 90.0%        │
│ 2 │ produto│ mantega  │ 1           │ 92.7%        │
└───┴────────┴──────────┴─────────────┴──────────────┘
```

### Interactive Review
```
╔═══════════════════════════════════════════════════╗
║              Review [1/2]                         ║
╠═══════════════════════════════════════════════════╣
║ Column: produto                                   ║
║ Suspicious Value: 'qeijo'                         ║
║ Occurrences: 2 | Top Confidence: 90.0%            ║
╚═══════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────┐
│                     Suggestions                             │
├───┬──────────┬────────────┬──────────────────────────────┤
│ # │ Word     │ Confidence │ Algorithm Scores             │
├───┼──────────┼────────────┼──────────────────────────────┤
│ 1 │ queijo   │ 90.0%      │ lev:0.83 | br_:1.00 | ...   │
│ 2 │ feijão   │ 67.9%      │ lev:0.67 | jar:0.82 | ...   │
└───┴──────────┴────────────┴──────────────────────────────┘

┌─────────────────────────────────────────┐
│              Actions                    │
├─────────────────────────────────────────┤
│  1 - Replace with 'queijo'              │
│  s - Skip (keep original)               │
│  i - Ignore (mark as correct)           │
│  e - Edit manually                      │
│  q - Quit review                        │
└─────────────────────────────────────────┘

Your choice: _
```

### Final Summary
```
╔═══════════════════════════════════════════════════╗
║            ✓ Analysis Complete                    ║
║                                                   ║
║  Total corrections: 2                             ║
║  Total ignored: 0                                 ║
╚═══════════════════════════════════════════════════╝

┌─────────────────────────────────────────┐
│      Corrections to Apply               │
├──────────┬───┬─────────────────────────┤
│ Original │ → │ Corrected               │
├──────────┼───┼─────────────────────────┤
│ qeijo    │ → │ queijo                  │
│ mantega  │ → │ manteiga                │
└──────────┴───┴─────────────────────────┘

Save corrections to file? [Y/n]:
```

## Navigation

### Keyboard Shortcuts
- **Numbers (1-5)**: Select suggestion
- **s**: Skip current value
- **i**: Ignore (mark as correct)
- **e**: Edit manually
- **q**: Quit review
- **Enter**: Confirm/Continue

### Tips
1. Press `Ctrl+C` anytime to cancel
2. Use arrow keys for history in prompts
3. Use Tab for autocompletion (when available)
4. Default values shown in `[brackets]`

## Advantages Over CLI

✅ **More intuitive** - Step-by-step guidance
✅ **Visual feedback** - Color-coded, formatted output
✅ **Interactive review** - Easy to accept/reject suggestions
✅ **Better overview** - Tables and panels for clarity
✅ **No memorization** - All options shown on screen
✅ **Error recovery** - Easy to retry on mistakes

## Command-Line Mode Still Available

For automation and scripting:
```bash
python -m spell_checker analyze file.xlsx --no-interactive --output report.json
```

## Try It Now!

```bash
cd /home/mister/code/2025-2A-T09-ES11-G03/src/spell_checker
nix develop
cd ..
python -m spell_checker
```

Just hit Enter to use the sample data and see it in action! 🚀
