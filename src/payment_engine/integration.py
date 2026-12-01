from payment_engine.adapters.discovery import create_adapter
from payment_engine.core.pipeline import ProcessingPipeline


def process_message(source_format, raw_input):
    adapter = create_adapter(source_format)
    pipeline = ProcessingPipeline(adapter.parse)
    return pipeline.process(raw_input)
