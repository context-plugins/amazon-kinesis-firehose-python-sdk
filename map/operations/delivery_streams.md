<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeliveryStreams — operations

Accessor: `client.delivery_streams` · Source: `amazon_kinesis_firehose/apis/delivery_streams.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delivery_streams.create_delivery_stream

- **Route**: `POST /#CreateDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def create_delivery_stream(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDeliveryStreamErrorBody]`
- **Error**: `CreateDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target.py` |
| `CreateDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/create_delivery_stream_error.py` |

### client.delivery_streams.delete_delivery_stream

- **Route**: `POST /#DeleteDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def delete_delivery_stream(x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliveryStreamErrorBody]`
- **Error**: `DeleteDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDeliveryStreamOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_delete_delivery_stream.py` |
| `DeleteDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/delete_delivery_stream_error.py` |

### client.delivery_streams.describe_delivery_stream

- **Route**: `POST /#DescribeDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def describe_delivery_stream(x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliveryStreamErrorBody]`
- **Error**: `DescribeDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliveryStreamOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_describe_delivery_stream.py` |
| `DescribeDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/describe_delivery_stream_error.py` |

### client.delivery_streams.list_delivery_streams

- **Route**: `POST /#ListDeliveryStreams`
- **Auth**: `sigv4`
- **Signature**: `def list_delivery_streams(x_amz_target: XAmzTargetListDeliveryStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetListDeliveryStreamsOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_list_delivery_streams.py` |

### client.delivery_streams.put_record

- **Route**: `POST /#PutRecord`
- **Auth**: `sigv4`
- **Signature**: `def put_record(x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRecordErrorBody]`
- **Error**: `PutRecordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRecordOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_put_record.py` |
| `PutRecordErrorBody` | `amazon_kinesis_firehose/errors/put_record_error.py` |

### client.delivery_streams.put_record_batch

- **Route**: `POST /#PutRecordBatch`
- **Auth**: `sigv4`
- **Signature**: `def put_record_batch(x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRecordBatchErrorBody]`
- **Error**: `PutRecordBatchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRecordBatchOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_put_record_batch.py` |
| `PutRecordBatchErrorBody` | `amazon_kinesis_firehose/errors/put_record_batch_error.py` |

### client.delivery_streams.tag_delivery_stream

- **Route**: `POST /#TagDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def tag_delivery_stream(x_amz_target: XAmzTargetTagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagDeliveryStreamErrorBody]`
- **Error**: `TagDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagDeliveryStreamOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_tag_delivery_stream.py` |
| `TagDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/tag_delivery_stream_error.py` |

### client.delivery_streams.untag_delivery_stream

- **Route**: `POST /#UntagDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def untag_delivery_stream(x_amz_target: XAmzTargetUntagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagDeliveryStreamErrorBody]`
- **Error**: `UntagDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagDeliveryStreamOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_untag_delivery_stream.py` |
| `UntagDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/untag_delivery_stream_error.py` |

### client.delivery_streams.update_destination

- **Route**: `POST /#UpdateDestination`
- **Auth**: `sigv4`
- **Signature**: `def update_destination(x_amz_target: XAmzTargetUpdateDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDestinationErrorBody]`
- **Error**: `UpdateDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDestinationOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_update_destination.py` |
| `UpdateDestinationErrorBody` | `amazon_kinesis_firehose/errors/update_destination_error.py` |

