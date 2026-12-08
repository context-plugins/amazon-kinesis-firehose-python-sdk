# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonKinesisFirehoseClient](amazon_kinesis_firehose/client.py)

## DeliveryStreams

> Source: [DeliveryStreams](amazon_kinesis_firehose/apis/delivery_streams.py)

<details>
<summary><code>def create_delivery_stream(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Firehose stream. By default, you can create up to 5,000 Firehose streams per Amazon Web Services Region. This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is CREATING. After the Firehose stream is created, its status is ACTIVE and it now accepts data. If the Firehose stream creation fails, the status transitions to CREATING_FAILED. Attempts to send data to a delivery stream that is not in the ACTIVE state cause an exception. To check the state of a Firehose stream, use DescribeDeliveryStream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. A Firehose stream can be configured to receive records directly from providers using PutRecord or PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis data stream as input, set the DeliveryStreamType parameter to KinesisStreamAsSource, and provide the Kinesis stream Amazon Resource Name (ARN) and role ARN in the KinesisStreamSourceConfiguration parameter. To create a Fi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.create_delivery_stream(
    XAmzTarget.FIREHOSE_20150804_CREATE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.create_delivery_stream(
    XAmzTarget.FIREHOSE_20150804_CREATE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_kinesis_firehose/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [CreateDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/create_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/create_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_delivery_stream(x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Firehose stream and its data. You can delete a Firehose stream only if it is in one of the following states: ACTIVE, DELETING, CREATING_FAILED, or DELETING_FAILED. You can't delete a Firehose stream that is in the CREATING state. To check the state of a Firehose stream, use DescribeDeliveryStream. DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose stream is marked for deletion, and it goes into the DELETING state.While the Firehose stream is in the DELETING state, the service might continue to accept records, but it doesn't make any guarantees with respect to delivering the data. Therefore, as a best practice, first stop any applications that are sending records before you delete a Firehose stream. Removal of a Firehose stream that is in the DELETING state is a low priority operation for the service. A stream may remain in the DELETING state for several minutes. Therefore, as a best practice, applications should not wait for streams in the DELETING state to be removed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.delete_delivery_stream(
    XAmzTargetDeleteDeliveryStream.FIREHOSE_20150804_DELETE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.delete_delivery_stream(
    XAmzTargetDeleteDeliveryStream.FIREHOSE_20150804_DELETE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDeliveryStreamOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_delete_delivery_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [DeleteDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/delete_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/delete_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_delivery_stream(x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified Firehose stream and its status. For example, after your Firehose stream is created, call DescribeDeliveryStream to see whether the Firehose stream is ACTIVE and therefore ready for data to be sent to it. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If the status is DELETING_FAILED, you can force deletion by invoking DeleteDeliveryStream again but with DeleteDeliveryStreamInput$AllowForceDelete set to true.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.describe_delivery_stream(
    XAmzTargetDescribeDeliveryStream.FIREHOSE_20150804_DESCRIBE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.describe_delivery_stream(
    XAmzTargetDescribeDeliveryStream.FIREHOSE_20150804_DESCRIBE_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliveryStreamOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_describe_delivery_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [DescribeDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/describe_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/describe_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_delivery_streams(x_amz_target: XAmzTargetListDeliveryStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your Firehose streams in alphabetical order of their names. The number of Firehose streams might be too large to return using a single call to ListDeliveryStreams. You can limit the number of Firehose streams returned, using the Limit parameter. To determine whether there are more delivery streams to list, check the value of HasMoreDeliveryStreams in the output. If there are more Firehose streams to list, you can request them by calling this operation again and setting the ExclusiveStartDeliveryStreamName parameter to the name of the last Firehose stream returned in the last call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.list_delivery_streams(
    XAmzTargetListDeliveryStreams.FIREHOSE_20150804_LIST_DELIVERY_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.list_delivery_streams(
    XAmzTargetListDeliveryStreams.FIREHOSE_20150804_LIST_DELIVERY_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeliveryStreamsOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_list_delivery_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [RawError](amazon_kinesis_firehose/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_kinesis_firehose/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_record(x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRecordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream, use PutRecordBatch. Applications using these operations are referred to as producers. By default, each Firehose stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream. For more information about limits and how to request an increase, see Amazon Firehose Limits. Firehose accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. You must specify the name of the Firehose stream and the data record when using PutRecord. The data record consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a segment from a log file, geographic location data, website clickstream data, and so on. For multi record de

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.put_record(XAmzTargetPutRecord.FIREHOSE_20150804_PUT_RECORD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecordErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.put_record(
    XAmzTargetPutRecord.FIREHOSE_20150804_PUT_RECORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRecordOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_put_record.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [PutRecordErrorBody](amazon_kinesis_firehose/errors/put_record_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRecordErrorBody](amazon_kinesis_firehose/errors/put_record_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 503 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_record_batch(x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRecordBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per producer than when writing single records. To write single data records into a Firehose stream, use PutRecord. Applications using these operations are referred to as producers. Firehose accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. For information about service quota, see Amazon Firehose Quota. Each PutRecordBatch request supports up to 500 records. Each record in the request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request. These limits cannot be changed. You must specify the name of the Firehose stream and the data record when using PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For example, it could be a segment from a log file, geographic location data, website clickstream data, an

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.put_record_batch(
    XAmzTargetPutRecordBatch.FIREHOSE_20150804_PUT_RECORD_BATCH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecordBatchErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.put_record_batch(
    XAmzTargetPutRecordBatch.FIREHOSE_20150804_PUT_RECORD_BATCH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRecordBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRecordBatchOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_put_record_batch.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [PutRecordBatchErrorBody](amazon_kinesis_firehose/errors/put_record_batch_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRecordBatchErrorBody](amazon_kinesis_firehose/errors/put_record_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 503 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_delivery_stream(x_amz_target: XAmzTargetTagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and descriptions or other types of information that can help you distinguish the Firehose stream. For more information about tags, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management User Guide. Each Firehose stream can have up to 50 tags. This operation has a limit of five transactions per second per account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.tag_delivery_stream(
    XAmzTargetTagDeliveryStream.FIREHOSE_20150804_TAG_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.tag_delivery_stream(
    XAmzTargetTagDeliveryStream.FIREHOSE_20150804_TAG_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagDeliveryStreamOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_tag_delivery_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [TagDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/tag_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/tag_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_delivery_stream(x_amz_target: XAmzTargetUntagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after this operation successfully completes. If you specify a tag that doesn't exist, the operation ignores it. This operation has a limit of five transactions per second per account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.untag_delivery_stream(
    XAmzTargetUntagDeliveryStream.FIREHOSE_20150804_UNTAG_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.untag_delivery_stream(
    XAmzTargetUntagDeliveryStream.FIREHOSE_20150804_UNTAG_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagDeliveryStreamOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_untag_delivery_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [UntagDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/untag_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/untag_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_destination(x_amz_target: XAmzTargetUpdateDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified destination of the specified Firehose stream. Use this operation to change the destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination). The update might not occur immediately. The target Firehose stream remains active while the configurations are updated, so data writes to the Firehose stream can continue during this process. The updated configurations are usually effective within a few minutes. Switching between Amazon OpenSearch Service and other services is not supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch Service destination. If the destination type is the same, Firehose merges the configuration parameters specified with the destination configuration that already exists on the delivery stream. If any of the parameters are not specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if EncryptionConfiguration is not specified, then the existing EncryptionConfiguration is maintained on the destination

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delivery_streams.with_raw_response.update_destination(
    XAmzTargetUpdateDestination.FIREHOSE_20150804_UPDATE_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDestinationErrorBody
```

**Async**

```python
result = await async_client.delivery_streams.with_raw_response.update_destination(
    XAmzTargetUpdateDestination.FIREHOSE_20150804_UPDATE_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDestinationOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_update_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [UpdateDestinationErrorBody](amazon_kinesis_firehose/errors/update_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDestinationErrorBody](amazon_kinesis_firehose/errors/update_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_kinesis_firehose/apis/operations.py)

<details>
<summary><code>def list_tags_for_delivery_stream(x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForDeliveryStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second per account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_delivery_stream(
    XAmzTargetAmazonKinesisFirehoseOperationsApi.FIREHOSE_20150804_LIST_TAGS_FOR_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForDeliveryStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_delivery_stream(
    XAmzTargetAmazonKinesisFirehoseOperationsApi.FIREHOSE_20150804_LIST_TAGS_FOR_DELIVERY_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForDeliveryStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_amazon_kinesis_firehose_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [ListTagsForDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/list_tags_for_delivery_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForDeliveryStreamErrorBody](amazon_kinesis_firehose/errors/list_tags_for_delivery_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_delivery_stream_encryption(x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDeliveryStreamEncryptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns immediately. When you invoke it, Firehose first sets the encryption status of the stream to ENABLING, and then to ENABLED. The encryption status of a Firehose stream is the Status property in DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to ENABLING_FAILED. You can continue to read and write data to your Firehose stream while the encryption status is ENABLING, but the data is not encrypted. It can take up to 5 seconds after the encryption status changes to ENABLED before all records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check the encryption status of a Firehose stream, use DescribeDeliveryStream. Even if encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type CUSTOMER_MANAGED_CMK, Firehose

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_delivery_stream_encryption(
    XAmzTargetStartDeliveryStreamEncryption.FIREHOSE_20150804_START_DELIVERY_STREAM_ENCRYPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDeliveryStreamEncryptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_delivery_stream_encryption(
    XAmzTargetStartDeliveryStreamEncryption.FIREHOSE_20150804_START_DELIVERY_STREAM_ENCRYPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDeliveryStreamEncryptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDeliveryStreamEncryptionOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_start_delivery_stream_encryption.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [StartDeliveryStreamEncryptionErrorBody](amazon_kinesis_firehose/errors/start_delivery_stream_encryption_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDeliveryStreamEncryptionErrorBody](amazon_kinesis_firehose/errors/start_delivery_stream_encryption_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_delivery_stream_encryption(x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopDeliveryStreamEncryptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns immediately. When you invoke it, Firehose first sets the encryption status of the stream to DISABLING, and then to DISABLED. You can continue to read and write data to your stream while its status is DISABLING. It can take up to 5 seconds after the encryption status changes to DISABLED before all records written to the Firehose stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check the encryption state of a Firehose stream, use DescribeDeliveryStream. If SSE is enabled using a customer managed CMK and then you invoke StopDeliveryStreamEncryption, Firehose schedules the related KMS grant for retirement and then retires it after it ensures that it is finished delivering records to the destination. The StartDeliveryStreamEncryption and StopDeliveryStreamEncryption operations have a combined limit of 25 calls per Firehose stream per 24 hours. For example, you reach the limit if you call StartDeliveryStreamEncryption

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_delivery_stream_encryption(
    XAmzTargetStopDeliveryStreamEncryption.FIREHOSE_20150804_STOP_DELIVERY_STREAM_ENCRYPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDeliveryStreamEncryptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_delivery_stream_encryption(
    XAmzTargetStopDeliveryStreamEncryption.FIREHOSE_20150804_STOP_DELIVERY_STREAM_ENCRYPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDeliveryStreamEncryptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDeliveryStreamEncryptionOrStr](amazon_kinesis_firehose/models/enums/x_amz_target_stop_delivery_stream_encryption.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kinesis_firehose/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kinesis_firehose/core/results.py)&#91;None, [StopDeliveryStreamEncryptionErrorBody](amazon_kinesis_firehose/errors/stop_delivery_stream_encryption_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopDeliveryStreamEncryptionErrorBody](amazon_kinesis_firehose/errors/stop_delivery_stream_encryption_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kinesis_firehose/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

