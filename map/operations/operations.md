<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_kinesis_firehose/apis/operations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.list_tags_for_delivery_stream

- **Route**: `POST /#ListTagsForDeliveryStream`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_delivery_stream(x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForDeliveryStreamErrorBody]`
- **Error**: `ListTagsForDeliveryStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_amazon_kinesis_firehose_operations_api.py` |
| `ListTagsForDeliveryStreamErrorBody` | `amazon_kinesis_firehose/errors/list_tags_for_delivery_stream_error.py` |

### client.operations.start_delivery_stream_encryption

- **Route**: `POST /#StartDeliveryStreamEncryption`
- **Auth**: `sigv4`
- **Signature**: `def start_delivery_stream_encryption(x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDeliveryStreamEncryptionErrorBody]`
- **Error**: `StartDeliveryStreamEncryptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDeliveryStreamEncryptionOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_start_delivery_stream_encryption.py` |
| `StartDeliveryStreamEncryptionErrorBody` | `amazon_kinesis_firehose/errors/start_delivery_stream_encryption_error.py` |

### client.operations.stop_delivery_stream_encryption

- **Route**: `POST /#StopDeliveryStreamEncryption`
- **Auth**: `sigv4`
- **Signature**: `def stop_delivery_stream_encryption(x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDeliveryStreamEncryptionErrorBody]`
- **Error**: `StopDeliveryStreamEncryptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDeliveryStreamEncryptionOrStr` | `amazon_kinesis_firehose/models/enums/x_amz_target_stop_delivery_stream_encryption.py` |
| `StopDeliveryStreamEncryptionErrorBody` | `amazon_kinesis_firehose/errors/stop_delivery_stream_encryption_error.py` |

