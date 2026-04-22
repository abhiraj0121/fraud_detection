from backend.services.feature_engineering import build_features


def main():
    print("🚀 Building fraud features...")

    df = build_features()

    print("✅ Feature engineering complete")
    print(df.head())

    df.to_csv("features_output.csv", index=False)
    print("💾 Saved to features_output.csv")


if __name__ == "__main__":
    main()
