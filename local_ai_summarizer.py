#!/usr/bin/env python3

import click
import subprocess
import tempfile
import requests
from pathlib import Path

@click.command()
@click.argument('text', required=False)
@click.option('--file', type=click.Path(exists=True), help='Path to a file to summarize.')
@click.option('--url', help='URL to summarize.')
@click.option('--model', default='llama.cpp', type=click.Choice(['llama.cpp', 'ollama']), help='Local AI model to use.')
def summarize(text, file, url, model):
    """Summarize text, files, or URLs using local AI models."""
    input_text = ""

    if text:
        input_text = text
    elif file:
        with open(file, 'r') as f:
            input_text = f.read()
    elif url:
        response = requests.get(url)
        response.raise_for_status()
        input_text = response.text
    else:
        raise click.UsageError('No input provided. Use text, --file, or --url.')

    # Save input to a temporary file
    with tempfile.NamedTemporaryFile(mode='w+', delete=False) as tmp:
        tmp.write(input_text)
        tmp_path = tmp.name

    # Call local AI model
    if model == 'llama.cpp':
        cmd = [
            'llama-cli',
            '-m', 'models/7B/ggml-model-q4_0.bin',
            '-p', f'Summarize the following text: {input_text}',
            '--temp', '0.7',
            '--repeat_penalty', '1.1',
            '--n-predict', '200'
        ]
    elif model == 'ollama':
        cmd = [
            'ollama',
            'run', 'llama2',
            f'Summarize the following text: {input_text}'
        ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        click.echo(result.stdout)
    except subprocess.CalledProcessError as e:
        click.echo(f"Error: {e.stderr}")
    finally:
        Path(tmp_path).unlink()

if __name__ == '__main__':
    summarize()