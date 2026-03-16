# being able to Output and other datat into files is a very useful skill in  writing hakcin tools


#  Read a word list ( example rockyou.txt)

# when opening the files we specify certain parameter slike the persmision and the files name 
with open("wordlist.txt", "r", encoding="utf-8", errors="ignore") as f:  # reding the test wordlist  files and setting the file to the object f soo the f object cna be manipulated but the cod belwo 
    passwords = [line.strip() for line in f]  # looping through every line in f   to read Password values


#  writign the scan results to a  files 
results = {
    "10.10.2.1": [22, 80, 443],
    "192.168.1.5": [21, 8080]
}

with open("results.txt", "w") as f:
    for ip, ports in results.items():
        f.write(f"{ip}: {ports}\n")   #  code to write thevlaues to the results files