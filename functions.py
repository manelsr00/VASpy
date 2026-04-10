def get_ibrion(lines, debug = 0):
    for line in lines: 
        if 'IBRION' in line:
            if debug > 0:  print(f'IBRION line: {line}')
            value = line.split()[2]
            assert value.isdigit(), f'IBRION value is not a digit: {value}'
            return int(value)