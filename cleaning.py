def trim_excess_commas(input_file, output_file, max_commas):
  with (
      open(input_file, 'r') as infile,
      open(output_file, 'w') as outfile,
  ):
    for line in infile:
      # Separate the newline character so we don't accidentally strip it
      newline = '\n' if line.endswith('\n') else ''
      content = line.rstrip('\r\n')

      comma_count = content.count(',')

      # If there are too many commas, remove the excess ones from the right
      if comma_count > max_commas:
        excess = comma_count - max_commas
        parts = content.rsplit(',', excess)
        content = ''.join(parts)

      outfile.write(content + newline)


# --- Example Usage ---
if __name__ == '__main__':
  INPUT_CSV = 'Goalies.csv'
  OUTPUT_CSV = 'cleaned_goalies.csv'
  N = 22  # Maximum allowed commas per row

  trim_excess_commas(INPUT_CSV, OUTPUT_CSV, N)
  print(f'Done! Saved cleaned file to {OUTPUT_CSV}')