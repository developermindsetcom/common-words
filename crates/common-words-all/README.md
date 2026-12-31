# common-words-all

Most common words sorted by ngram frequency. 

Available in the following languages:

- Chinese
- English
- French
- German
- Hebrew
- Italian
- Russian
- Spanish

Single words only (ngram size 1; other sizes return an empty list):

- Arabic
- Dutch
- Korean
- Polish
- Portuguese
- Turkish
- Ukrainian

Available ngram sizes:

- 1
- 2
- 3
- 4
- 5

## Usage

Get top 10 english ngrams:

```rust
let top = get_top(Language::English, 10, NgramSize::One);
```

## Examples

### Simple

You can specify features of language (`english`) and ngram size (`one`)

```shell
cargo run --example simple --no-default-features -F english -F one --release
```

## Data

Dataset version 20200217 from [Google Books](https://storage.googleapis.com/books/ngrams/books/datasetsv3.html)

Arabic, Dutch, Korean, Polish, Portuguese, Turkish and Ukrainian come from [FrequencyWords](https://github.com/hermitdave/FrequencyWords) by Hermit Dave, based on [OpenSubtitles 2018](https://opus.nlpl.eu/OpenSubtitles-v2018.php). They reflect film and TV dialogue, so their counts are not comparable with the Google Books data. Changes made: non-word tokens removed, leaked Russian text estimated and removed from the Ukrainian words and counts (some may remain), spellings normalized, cut to the top 10,000 words, cumulative share added. See `scripts/fetch_frequency_words.py` in the repository.

## License

Code: [MIT](./LICENSE)

Word lists for the seven FrequencyWords languages above: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

## Copyright

© 2024 - 2027, Eugene Hauptmann
