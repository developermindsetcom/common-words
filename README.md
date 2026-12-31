# common-words

The most common words and phrases in 15 languages, sorted by frequency, as a Rust crate and as plain CSV files.

## Quick start

From a checkout of this repository, run the example:

```shell
cd crates/common-words-all
cargo run --example simple --no-default-features -F english -F one --release
```

To use the crate in your project, add it with the languages and sizes you need:

```toml
[dependencies]
common-words-all = { git = "https://github.com/developermindsetcom/common-words", default-features = false, features = ["english", "one"] }
```

```rust
use common_words_all::{get_array, get_top, Language, NgramSize};

fn main() {
    // The 10 most common English words
    let top = get_top(Language::English, 10, NgramSize::One);
    println!("{top:?}");

    // Full records, including counts
    for record in get_array(Language::English, NgramSize::One).iter().take(3) {
        println!("{} {}", record.ngram, record.freq);
    }
}
```

## Languages

| Languages | Sizes | Source |
|---|---|---|
| Chinese (simplified), English, French, German, Hebrew, Italian, Russian, Spanish | 1 to 5 words | Google Books |
| Arabic, Dutch, Korean, Polish, Portuguese, Turkish, Ukrainian | Single words only | FrequencyWords (subtitles) |

For the single-word languages, other sizes return an empty list.

Most languages have 10,000 single words, 5,000 two-word phrases, 3,000 three-word phrases, and 1,000 each of four and five words. Hebrew has fewer phrases of three words or more.

## Features

- **Languages:** the lowercase language name, such as `french`, or `all` for every language.
- **Sizes:** `one`, `two`, `three`, `four`, `five`.
- **Default:** `english` with all five sizes.

Enable at least one language and one size. The lists are compiled into the crate, so enabling fewer features keeps builds faster.

## Data

The CSV files are in [`data/ngrams`](./data/ngrams), named `<size>grams_<language>.csv`.

| Column | Meaning |
|---|---|
| `ngram` | The word or phrase |
| `freq` | Number of occurrences in the source |
| `cumshare` | Share of the source covered by this word and all more common ones (single words only) |
| `en` | English translation (some lists only) |

Counts from the two sources are not comparable: one reflects books, the other film and TV dialogue.

The Ukrainian list needs extra care. Its source contained a lot of Russian text, which was estimated and removed, so its counts are approximate and a few Russian words remain.

### Updating the data

1. To rebuild the FrequencyWords lists, run `python3 scripts/fetch_frequency_words.py`.
2. In `crates/common-words-all/build.rs`, uncomment `build()?;`.
3. Run `cargo build` in `crates/common-words-all` to regenerate `src/generated`.
4. Comment `build()?;` out again.

A new language also needs a feature in `Cargo.toml`, a `Language` variant in `src/types.rs`, and a match arm in `src/lib.rs`.

## License

- **Code:** [MIT](./crates/common-words-all/LICENSE)
- **Arabic, Dutch, Korean, Polish, Portuguese, Turkish and Ukrainian lists:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted from [FrequencyWords](https://github.com/hermitdave/FrequencyWords) by Hermit Dave, based on [OpenSubtitles 2018](https://opus.nlpl.eu/OpenSubtitles-v2018.php). The [crate README](./crates/common-words-all/README.md#data) lists the changes made.
- **Other lists:** based on [Google Books Ngrams](https://storage.googleapis.com/books/ngrams/books/datasetsv3.html), version 20200217.

© 2024 - 2027, Eugene Hauptmann
