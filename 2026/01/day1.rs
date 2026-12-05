use aocl::*;
use std::collections::BinaryHeap;
use std::collections::HashMap;
use std::path::Path;

fn solve(input_file: &Path, p1: bool) -> i32 {
    let lines = read_lines(input_file);

    let mut counter = HashMap::new();
    lines.iter().for_each(|line| {
        let n = line.parse::<i32>().unwrap();
        let old = counter.get(&n).unwrap_or(&0);
        counter.insert(n, old + 1);
    } );

    let mut heap = BinaryHeap::<(i32, i32)>::new();
    let sign = match p1 { true => 1, false => -1 };
    counter.iter().for_each(|item| {
        heap.push((sign * item.1.clone(), item.0.clone()));
    } );

    heap.pop().unwrap().1 * heap.pop().unwrap().1 * heap.pop().unwrap().1
}

fn main() {
    let input_file = "input";
    let expected = match input_file {
        "input" => (329571312, 158870400),
        "example" => (186276, 193050),
        _ => unreachable!(),
    };

    run(file!(), input_file, expected.0, |f| solve(f, true));
    run(file!(), input_file, expected.1, |f| solve(f, false));
}
