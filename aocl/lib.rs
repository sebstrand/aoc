//! Shared helpers for Rust solutions, mirroring the Python `aocl` package.

use std::collections::hash_map::Iter;
use std::fmt::Debug;
use std::fs;
use std::path::{Path, PathBuf};
use std::time::Instant;
use std::collections::HashMap;
use std::hash::Hash;

/// Runs `solve` on an input file of the puzzle and compares the answer with `expected`.
///
/// `source` is the solution's path as given by `file!()`, e.g. `2026/01/day1.rs`;
/// year and day are taken from it to find `input/<year>/<day>/<input_file>`.
pub fn run<T: PartialEq + Debug>(source: &str, input_file: &str, expected: T, solve: impl FnOnce(&Path) -> T) {
    let input = input_dir(source).join(input_file);
    println!("\nRunning {source}");
    println!("  Input = {}", input.display());

    let start = Instant::now();
    let answer = solve(&input);
    let elapsed = start.elapsed();

    if answer == expected {
        println!("Answer: {answer:?}");
    } else {
        println!("==== WRONG ANSWER ====");
        println!("  Expected: {expected:?}");
        println!("    Actual: {answer:?}");
    }
    println!("  Time: {elapsed:.2?}");
}

/// Reads a file into trimmed lines, skipping empty ones (like Python `read_lines` defaults).
pub fn read_lines(path: &Path) -> Vec<String> {
    read_string(path)
        .lines()
        .map(str::trim)
        .filter(|line| !line.is_empty())
        .map(String::from)
        .collect()
}

/// Reads a whole file into a string.
pub fn read_string(path: &Path) -> String {
    fs::read_to_string(path).unwrap_or_else(|e| panic!("cannot read {}: {e}", path.display()))
}

fn input_dir(source: &str) -> PathBuf {
    let parts: Vec<&str> = Path::new(source).iter().filter_map(|p| p.to_str()).collect();
    let [.., year, day, _file] = parts[..] else {
        panic!("expected <year>/<day>/<file> in source path, got {source}");
    };
    // file!() is relative to the crate root, so the root is needed to find inputs from any cwd.
    Path::new(env!("CARGO_MANIFEST_DIR")).join("input").join(year).join(day)
}

pub struct Counter<T> {
    counter: HashMap<T, usize>
}
impl<T: Hash + Eq> Counter<T> {
    /// Creates a new, empty counter.
    pub fn new() -> Counter<T> {
        Counter { counter: HashMap::new() }
    }

    /// Increments the count for a key and returns the new value.
    pub fn inc(&mut self, key: T) -> usize {
        let old = self.counter.entry(key).or_insert(0);
        *old += 1;
        *old
    }

    /// Gets the current count for a key. Will be 0 if no count added for that key.
    pub fn get(&self, key: T) -> &usize {
        self.counter.get(&key).unwrap_or(&0)
    }

    pub fn iter(&self) -> Iter<'_, T, usize> {
        self.counter.iter()
    }
}

impl<T: Hash + Eq> FromIterator<T> for Counter<T> {
    fn from_iter<I: IntoIterator<Item=T>>(iter: I) -> Self {
        let mut counter = Counter::new();
        for item in iter { counter.inc(item); }
        counter
    }
}
