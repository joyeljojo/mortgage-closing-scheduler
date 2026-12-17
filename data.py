# Sample data. All names and fees are fictional.
# Business rules are simplified from my experience in mortgage closing operations.

attorneys = {

    "Georgia": {

        "Scott Reid": {
            "counties": ["Fulton", "Dekalb", "Cobb"],
            "fee": 225,
            "type": "Physical"
        },

        "Spencer Smith": {
            "counties": ["Cherokee", "Fulton", "Forsyth"],
            "fee": 225,
            "type": "Physical"
        },

        "Mathew Dave": {
            "counties": ["Chatham", "Effingham"],
            "fee": 250,
            "type": "Physical"
        },

        "Rickson Kent": {
            "counties": ["Camden"],
            "fee": 180,
            "type": "Physical"
        },

        "Rio Paxton": {
            "counties": ["Richmond", "McDuffie"],
            "fee": 200,
            "type": "Physical"
        },

        "Romario Cruz": {
            "counties": ["All"],
            "fee": 50,
            "type": "Phone"
        }

    },

    "Massachusetts": {

        "Korbin Scott": {
            "counties": ["Norfolk"],
            "fee": 175,
            "type": "Physical"
        },

        "Silas Jonah": {
            "counties": ["Worcester", "Hampden"],
            "fee": 225,
            "type": "Physical"
        },

        "Patrick John": {
            "counties": ["Bristol", "Plymouth"],
            "fee": 240,
            "type": "Physical"
        },

        "Adam Davis": {
            "counties": ["Middlesex", "Essex", "Suffolk"],
            "fee": 230,
            "type": "Physical"
        },

        "Nathan Smith": {
            "counties": ["Norfolk", "Plymouth", "Essex", "Middlesex"],
            "fee": 170,
            "type": "Physical"
        },

        "Walter White": {
            "counties": ["All"],
            "fee": 30,
            "type": "Phone"
        }

    },

    "South Carolina": {

        "Skyler Jones": {
            "counties": ["Richland", "Lexington", "Kershaw"],
            "fee": 190,
            "type": "Physical"
        },

        "Flynn David": {
            "counties": ["Greenville", "Pickens", "Spartanburg"],
            "fee": 225,
            "type": "Physical"
        },

        "Gabriel Jesus": {
            "counties": ["Greenville", "Oconee", "Greenwood"],
            "fee": 225,
            "type": "Physical"
        },

        "Alexis Puttelas": {
            "counties": ["York", "Lancaster", "Chester"],
            "fee": 200,
            "type": "Physical"
        },

        "Aitana Watts": {
            "counties": ["Berkeley", "Charleston", "Dorchester", "Aiken"],
            "fee": 250,
            "type": "Physical"
        },

        "Jordan Blake": {
            "counties": ["All"],
            "fee": 30,
            "type": "Phone"
        }

    },

    "North Carolina": {

        "Samuel Peter": {
            "counties": ["Wake", "Johnston"],
            "fee": 150,
            "type": "Physical"
        },

        "Natasha John": {
            "counties": ["Durham", "Wake"],
            "fee": 150,
            "type": "Physical"
        },

        "Robert Johnson": {
            "counties": ["Guilford", "Forsyth"],
            "fee": 225,
            "type": "Physical"
        },

        "Paul David": {
            "counties": ["All"],
            "fee": 30,
            "type": "Phone"
        }
    },

    "West Virginia": {

        "Steve Smith": {
            "counties": ["All"],
            "fee": 30,
            "type": "Phone"
        }
    }
}

# DNU Attorney Restrictions
dnu_attorneys = {

    "First American Title": [
        "Scott Reid",
        "Skyler Jones"
    ],

    "Liberty Title": [
        "Spencer Smith",
        "Flynn David"
    ],

    "Old Republic Title": [
        "Adam Davis",
        "Robert Johnson"
    ],

    "Fidelity National Title": [
        "Nathan Smith",
        "Gabriel Jesus"
    ]

}