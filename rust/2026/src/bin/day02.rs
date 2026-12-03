use std::{fs};

fn main() {
    // let input = include_str!("../../inputs/day01.txt");  entspannter inport 
    let input = fs::read_to_string("inputs/day02.txt").expect("Not found");
    // println!("{}", input);

    println!("Part 1: {}", part1(&input));
    println!("Part 2: {}", part2(&input));
}

fn part1(input: &str) -> usize {
    let board = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";

    let mut prg_idx = 0;
    let mut step_count = 0;
    let mut board_idx = 1;
    while prg_idx < input.len() {
        step_count += 1;
        if input.chars().nth(prg_idx).unwrap() == board.chars().nth(board_idx).unwrap() {
            prg_idx += 1;
        }
        board_idx += 1;

        if board_idx == board.len() {
            board_idx = 0;
        }
    }
    step_count
}

fn part2(input: &str) -> usize {
    let board = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";

    let sort_order = "rvbgyo";

    let mut chars: Vec<char> = input.chars().collect();
    // println!("Chars: {:?}", chars);
    chars.sort_by_key(|&c| {
        sort_order.find(c).unwrap_or(usize::MAX)
    });

    let sorted_input: String = chars.into_iter().collect();

    // println!("Sorted input: {}", sorted_input);

    let mut prg_idx = 0;
    let mut step_count = 0;
    let mut board_idx = 1;
    while prg_idx < sorted_input.len() {
        step_count += 1;
        if sorted_input.chars().nth(prg_idx).unwrap() == board.chars().nth(board_idx).unwrap() {
            prg_idx += 1;
        }
        board_idx += 1;

        if board_idx == board.len() {
            board_idx = 0;
        }
    }
    step_count
}
