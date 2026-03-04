from core import simulation, plot_histograms

def main():
    result = simulation()
    print("Validation: ",result.validate())
    for k, v in result.stats.items():
        print(f"{k}: {v:.2f}")
    print("\nFull data: ")
    result.print_all_data()
    plot_histograms(result, bins=20)

if __name__ == "__main__":
    main()
