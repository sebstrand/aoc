use aocl::*;
use std::path::Path;

static WAYPOINTS: &str = "roygbvroygbv";

fn solve(input_file: &Path, p1: bool) -> Vec<i32> {
    let programs = read_lines(input_file);

    let mut distances = vec![];
    programs.iter().for_each(|program| {
        if p1 {
            distances.push(follow_program(&program));
        } else {
            // Count colors in program and generate program with most travel; going to same color is
            // furthest and robot starts on 'r', so go to as many r's as possible, then to all v's
            // (which is furthest from r in waypoints), then b's and so on.
            let counter = program.chars().collect::<Counter<_>>();

            let mut new_program = String::new();
            new_program += &String::from('r').repeat(*counter.get('r'));
            WAYPOINTS[1..WAYPOINTS.len() / 2]
                .chars()
                .rev()
                .for_each(|c| {
                    new_program += &String::from(c).repeat(*counter.get(c));
                } );
            distances.push(follow_program(&new_program));
        }
    } );

    distances
}

fn follow_program(program: &str) -> i32 {
    let mut distance = 0;
    let mut cur = 'r';
    for c in program.chars() {
        let from = WAYPOINTS.find(cur).unwrap();
        distance += 1 + WAYPOINTS[(from + 1)..].find(c).unwrap();
        cur = c;
    }
    distance as i32
}

fn main() {
    let input_file = "input";
    let expected = match input_file {
        "input" => (vec![3568], vec![5845]),
        "example" => (vec![16, 11, 30, 35], Vec::new()),
        "example2" => (Vec::new(), vec![32, 33, 55, 103]),
        _ => unreachable!(),
    };

    run(file!(), input_file, expected.0, |f| solve(f, true));
    run(file!(), input_file, expected.1, |f| solve(f, false));
}
