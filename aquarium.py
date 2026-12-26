
import curses
import random

REAL = [
    {
        "tail": "1",
        "color": 1,
        "size": "normal",
        "bits": [
            "01000011",
            "01000011"
        ]
    },
    {
        "tail": "2",
        "color": 2,
        "size": "normal",
        "bits": [
            "01111011",
            "01100110"
        ]
    },
    {
        "tail": "3",
        "color": 1,
        "size": "normal",
        "bits": [
            "01101001",
            "01110011"
        ]
    },
    {
        "tail": "4",
        "color": 2,
        "size": "normal",
        "bits": [
            "01101000",
            "01011111"
        ]
    },
    {
        "tail": "5",
        "color": 1,
        "size": "normal",
        "bits": [
            "01101011",
            "00110111"
        ]
    },
    {
        "tail": "6",
        "color": 2,
        "size": "normal",
        "bits": [
            "01110001",
            "00110010"
        ]
    },
    {
        "tail": "7",
        "color": 1,
        "size": "large",
        "bits": [
            "01111101"
        ]
    }
]

HINT = "Follow the numbered fish 1, 2, 3... in order. The giant one is last. q quits"
 