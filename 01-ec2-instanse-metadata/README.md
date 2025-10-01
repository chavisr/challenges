# EC2 Instance Metadata

A simple Python script for retrieving EC2 instance metadata using **Instance Metadata Service v2 (IMDSv2)**, with support for recursive metadata traversal and clean JSON output.

> [!NOTE]
> This project is based on the original work by bluprince13:
> https://github.com/bluprince13/aws-metadata-json/blob/master/src/get_metadata.py

---

## Quick Start

### Requirements

- Python 3.6+
- EC2 instance with access to the instance metadata service.

### Installation

Install dependencies (only `requests` required):

```bash
pip install requests
```

### Usage

```bash
python ec2_metadata.py
```

By default, it queries the `meta-data/` path.

To specify a custom metadata path:

```bash
python ec2_metadata.py meta-data/network/interfaces/
```

#### Show help message:

```bash
python ec2_metadata.py --help
```

---

## Example Output

```json
{
    "meta-data": {
        "ami-id": "ami-0883a1956e6e2539b",
        "ami-launch-index": 0,
        "ami-manifest-path": "(unknown)",
        "block-device-mapping": {
            "ami": "xvda",
            "root": "/dev/xvda"
        },
...
}
```

---

## Metadata Paths

Some commonly used metadata paths:

- `meta-data/`
- `meta-data/instance-id`
- `meta-data/ami-id`
- `meta-data/public-keys/`
- `dynamic/`

Refer to the [AWS EC2 Instance Metadata documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html#instancedata-data-categories) for full path options.

