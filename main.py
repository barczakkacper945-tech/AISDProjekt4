import sys
import random
from hamilton import generate_hamiltonian
from nonhamilton import generate_non_hamiltonian
from euler import find_euler_cycle
from cyclehamilton import find_hamilton_cycle


def print_graph(adj_matrix):
    for row in adj_matrix:
        print(" ".join(map(str, row)))

def main():
    if len(sys.argv) < 2:
        print("Błąd: Uruchom z argumentem --hamilton lub --non-hamilton")
        sys.exit(1)
    
    mode = sys.argv[1]
    
    if mode == "--hamilton":
        try:
            nodes = int(input("nodes> "))
            saturation = int(input("saturation> "))
            if nodes <= 10:
                print("Ilość wierzchołków musi być większa niż 10")
                return
            print(f"\nGenerowanie grafu Hamiltona ({nodes} węzłów, {saturation}% nasycenia)...")
            graph = generate_hamiltonian(nodes, saturation)
            print("\nMacierz sąsiedztwa:")
            print_graph(graph)
            print("\nSzukanie cyklu Eulera...")
            euler = find_euler_cycle(graph)
            print("Cykl Eulera:", euler if euler else "Brak")
            print("\nSzukanie cyklu Hamiltona...")
            hamilton = find_hamilton_cycle(graph)
            print("Cykl Hamiltona:", hamilton if hamilton else "Brak")
        except ValueError:
            print("Wprowadzono niepoprawne dane.")

    elif mode == "--non-hamilton":
        try:
            nodes = int(input("nodes> "))
            print(f"\nGenerowanie grafu Nie-Hamiltonowskiego ({nodes} węzłów, 50% nasycenia)...")
            graph = generate_non_hamiltonian(nodes, 50)
            print("\nMacierz sąsiedztwa:")
            print_graph(graph)
            print("\nSzukanie cyklu Hamiltona (oczekiwany brak)...")
            hamilton = find_hamilton_cycle(graph)
            print("Cykl Hamiltona:", hamilton if hamilton else "Brak")
        except ValueError:
            print("Wprowadzono niepoprawne dane.")
    else:
        print("Błąd: Nieznany argument. Użyj --hamilton lub --non-hamilton")

if __name__ == "__main__":
    sys.setrecursionlimit(2000)
    main()