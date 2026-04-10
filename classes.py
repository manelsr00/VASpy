class OUTCAR():
    def __init__(self, filename, debug=0):
        self.filename = filename
        self.frequencies = []
        self.zpe =      None
        self.natoms =   None
        self.elec =     None
        self.Htot =     None
        self.coord =    None
        self.get_lines()
        self.set_ibrion(self.lines, debug)

    def get_lines(self):
        with open(self.filename, 'r') as f:
            self.lines = f.readlines()

    def set_ibrion(self, lines, debug=0):
        self.ibrion = get_ibrion(lines, debug)
        if self.ibrion in [5, 6, 7, 8]:
            self.job_type = 'FREQ'
        elif self.ibrion in [1, 2, 3, 4]:
            self.job_type = 'OPT'
        elif self.ibrion == -1:
            self.job_type = 'SP'
        else: 
            self.job_type = 'UNKNOWN'


    def get_coord(self):
        with open(self.filename, 'r') as f:
            lines = f.readlines()
            for i, line in enumerate(lines):
                if 'POSITION' in line and 'TOTAL-FORCE' in line:
                    natoms = int(lines[i-1].split()[0])
                    self.natoms = natoms
                    coord = []
                    for j in range(natoms):
                        coord.append([float(x) for x in lines[i+2+j].split()[:3]])
                    self.coord = np.array(coord)
                    break

    
    def read_frequencies(self):
        with open(self.filename, 'r') as f:
            lines = f.readlines()
            for i, line in enumerate(lines):
                if 'THz' in line and 'cm-1' in line:
                    freqs = line.split()[2:]
                    self.frequencies = [float(freq) for freq in freqs]
                    break

    def __repr__(self):
        to_print = f'--------- OUTCAR Object -----------\n'
        to_print += f' Filename         = {self.filename}\n'
        to_print += f' Frequencies      = {self.frequencies} cm^-1\n'
        to_print += f' ZPE              = {self.zpe} J\n'
        to_print += f' Number of atoms  = {self.natoms}\n'
        to_print += f' IBRION           = {self.ibrion}\n'
        to_print += f' JOB_TYPE         = {self.job_type}\n'
        to_print += f'---------------------------------------\n'
        return to_print
