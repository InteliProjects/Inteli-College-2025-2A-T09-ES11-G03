# Dictionary Guide

## Overview

Dictionaries are optional reference files containing known-correct values for validation.

## When to Use

### ✅ Use a Dictionary When:
- Validating against an official catalog (e.g., product SKUs, city names)
- Enforcing strict value constraints
- All or most values in your data might be incorrect
- Domain-specific terminology (medical, legal, technical)

### ⛔ Skip Dictionary When:
- You have diverse, correct data with occasional typos
- Values are user-generated but mostly correct
- You want to find unusual/rare values
- First-time exploration of data quality

## Format

Dictionaries can be **JSON** or **TXT** format:

### JSON (Recommended)
```json
[
  "queijo",
  "manteiga",
  "leite",
  "pão"
]
```

### Text (one per line)
```
queijo
manteiga
leite
pão
```

## Provided Dictionaries

### products.json
Common Brazilian food products:
- Dairy: queijo, manteiga, leite, iogurte
- Grains: arroz, feijão, macarrão, farinha, pão
- Proteins: frango, carne, peixe, ovo
- Produce: tomate, cebola, alho, batata, etc.
- Beverages: café, suco, água, refrigerante

**Use for**: Product name validation, grocery/food data

### cities.json
Major Brazilian cities:
- Capitals: São Paulo, Rio de Janeiro, Brasília
- Metro areas: Campinas, Guarulhos, etc.

**Use for**: Location/address validation

## Example Usage

### Interactive Mode
```bash
python -m spell_checker

# When prompted:
# "Do you have a reference dictionary file? [y/n]" → y
# "Enter path to dictionary file:" → spell_checker/products.json
```

### Command-Line Mode
```bash
python -m spell_checker analyze data.xlsx \
  --columns produto \
  --dictionary spell_checker/products.json
```

## Creating Custom Dictionaries

### For Products
```bash
# Extract unique products from your database
echo '["SKU001", "SKU002", "SKU003"]' > my_products.json

# Or from CSV
cut -d',' -f1 products.csv | sort -u > products.txt
```

### For Cities/Locations
```bash
# Brazilian cities
echo '["São Paulo", "Rio de Janeiro", "Curitiba"]' > cities.json
```

### For Custom Terms
```bash
# Medical terms, company names, etc.
cat > terms.txt << EOF
diabetes
hipertensão
cardiologia
EOF
```

## How It Works

### Without Dictionary (Auto-Detection)
1. Compares each value against **other values in same column**
2. Finds similar words using 5 algorithms
3. Flags values that are:
   - Similar to more common values (frequency-based)
   - High confidence matches (>80%)

**Example:**
```
Column has: queijo (3x), qeijo (1x)
Result: "qeijo" flagged as likely typo of "queijo"
```

### With Dictionary (Validation Mode)
1. Compares each value against **dictionary entries**
2. Finds closest matches
3. Flags ALL values not in dictionary

**Example:**
```
Dictionary: ["queijo", "manteiga", "leite"]
Column has: queijo, qeijo, ketchup
Result: "qeijo" and "ketchup" flagged
```

## Best Practices

1. **Start without dictionary** - See what the auto-detection finds
2. **Review findings** - Understand your data quality
3. **Create dictionary** - If you need strict validation
4. **Keep it updated** - Add new valid values as they appear

## Testing

Try both modes with sample data:

```bash
# Auto-detection mode
python -m spell_checker
# Select: spell_checker/sample_data.csv
# Select: column 4 (produto)
# Dictionary: no

# Dictionary mode
python -m spell_checker
# Select: spell_checker/sample_data.csv
# Select: column 4 (produto)
# Dictionary: yes
# Path: spell_checker/products.json
```

Compare the results! Dictionary mode will be stricter.

## Column-Specific Dictionaries

For different columns, use different dictionaries:

```bash
# Manually specify per column
# Column "produto" → products.json
# Column "cidade" → cities.json
```

(Currently the TUI uses the same dictionary for all selected columns - can be enhanced)

## Tips

- Keep dictionaries **lowercase** if you want case-insensitive matching
- Include **common variations** (e.g., "São Paulo", "Sao Paulo")
- Start **small** and grow the dictionary over time
- **Document** where the dictionary came from
