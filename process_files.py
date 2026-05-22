def process_files(file_path1, file_path2):
  import os
  import glob
  lines = []
  all_lines = []
  first_file_processed = False
  pattern = os.path.join(file_path1, "????-??-??-??-??-*.csv")
  for file_path1 in glob.glob(pattern):
      with open(file_path1, "r") as f:
        lines = f.readlines()
        if not first_file_processed:
          all_lines.extend(lines)
          first_file_processed = True
        else:
          all_lines.extend(lines[1:])  # Пропускаем заголовок

  file_path2=file_path2+'combined_data.csv'
  with open(file_path2, 'w') as f:
    for l in all_lines:
      f.write(l)
