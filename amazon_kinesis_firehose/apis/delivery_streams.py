from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_delivery_stream_error import CreateDeliveryStreamErrorBody, create_delivery_stream_error_mapper
from ..errors.delete_delivery_stream_error import DeleteDeliveryStreamErrorBody, delete_delivery_stream_error_mapper
from ..errors.describe_delivery_stream_error import (
    DescribeDeliveryStreamErrorBody,
    describe_delivery_stream_error_mapper,
)
from ..errors.put_record_batch_error import PutRecordBatchErrorBody, put_record_batch_error_mapper
from ..errors.put_record_error import PutRecordErrorBody, put_record_error_mapper
from ..errors.tag_delivery_stream_error import TagDeliveryStreamErrorBody, tag_delivery_stream_error_mapper
from ..errors.untag_delivery_stream_error import UntagDeliveryStreamErrorBody, untag_delivery_stream_error_mapper
from ..errors.update_destination_error import UpdateDestinationErrorBody, update_destination_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_delivery_stream import XAmzTargetDeleteDeliveryStreamOrStr
from ..models.enums.x_amz_target_describe_delivery_stream import XAmzTargetDescribeDeliveryStreamOrStr
from ..models.enums.x_amz_target_list_delivery_streams import XAmzTargetListDeliveryStreamsOrStr
from ..models.enums.x_amz_target_put_record import XAmzTargetPutRecordOrStr
from ..models.enums.x_amz_target_put_record_batch import XAmzTargetPutRecordBatchOrStr
from ..models.enums.x_amz_target_tag_delivery_stream import XAmzTargetTagDeliveryStreamOrStr
from ..models.enums.x_amz_target_untag_delivery_stream import XAmzTargetUntagDeliveryStreamOrStr
from ..models.enums.x_amz_target_update_destination import XAmzTargetUpdateDestinationOrStr
from ..server.server import Server


class DeliveryStreams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeliveryStreamsWithRawResponse(client, server, auth)

    def create_delivery_stream(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Firehose stream. By default, you can create up to 5,000 Firehose streams per Amazon Web Services
        Region. This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is
        CREATING. After the Firehose stream is created, its status is ACTIVE and it now accepts data. If the Firehose
        stream creation fails, the status transitions to CREATING_FAILED. Attempts to send data to a delivery stream
        that is not in the ACTIVE state cause an exception. To check the state of a Firehose stream, use
        DescribeDeliveryStream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and
        you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to
        delete it. A Firehose stream can be configured to receive records directly from providers using PutRecord or
        PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis
        data stream as input, set the DeliveryStreamType parameter to KinesisStreamAsSource, and provide the Kinesis
        stream Amazon Resource Name (ARN) and role ARN in the KinesisStreamSourceConfiguration parameter. To create a Fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; LimitExceededException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_delivery_stream(x_amz_target, request_options=request_options))

    def delete_delivery_stream(
        self, x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a Firehose stream and its data. You can delete a Firehose stream only if it is in one of the
        following states: ACTIVE, DELETING, CREATING_FAILED, or DELETING_FAILED. You can't delete a Firehose stream that
        is in the CREATING state. To check the state of a Firehose stream, use DescribeDeliveryStream.
        DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose
        stream is marked for deletion, and it goes into the DELETING state.While the Firehose stream is in the DELETING
        state, the service might continue to accept records, but it doesn't make any guarantees with respect to
        delivering the data. Therefore, as a best practice, first stop any applications that are sending records before
        you delete a Firehose stream. Removal of a Firehose stream that is in the DELETING state is a low priority
        operation for the service. A stream may remain in the DELETING state for several minutes. Therefore, as a best
        practice, applications should not wait for streams in the DELETING state to be removed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_delivery_stream(x_amz_target, request_options=request_options))

    def describe_delivery_stream(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Firehose stream and its status. For example, after your Firehose stream is created,
        call DescribeDeliveryStream to see whether the Firehose stream is ACTIVE and therefore ready for data to be sent
        to it. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke
        CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If
        the status is DELETING_FAILED, you can force deletion by invoking DeleteDeliveryStream again but with
        DeleteDeliveryStreamInput$AllowForceDelete set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_delivery_stream(x_amz_target, request_options=request_options))

    def list_delivery_streams(
        self, x_amz_target: XAmzTargetListDeliveryStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists your Firehose streams in alphabetical order of their names. The number of Firehose streams might be too
        large to return using a single call to ListDeliveryStreams. You can limit the number of Firehose streams
        returned, using the Limit parameter. To determine whether there are more delivery streams to list, check the
        value of HasMoreDeliveryStreams in the output. If there are more Firehose streams to list, you can request them
        by calling this operation again and setting the ExclusiveStartDeliveryStreamName parameter to the name of the
        last Firehose stream returned in the last call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_delivery_streams(x_amz_target, request_options=request_options))

    def put_record(
        self, x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream,
        use PutRecordBatch. Applications using these operations are referred to as producers. By default, each Firehose
        stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use
        PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream.
        For more information about limits and how to request an increase, see Amazon Firehose Limits. Firehose
        accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible
        that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to
        this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.
        You must specify the name of the Firehose stream and the data record when using PutRecord. The data record
        consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a
        segment from a log file, geographic location data, website clickstream data, and so on. For multi record de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; InvalidSourceException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_record(x_amz_target, request_options=request_options))

    def put_record_batch(
        self, x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per
        producer than when writing single records. To write single data records into a Firehose stream, use PutRecord.
        Applications using these operations are referred to as producers. Firehose accumulates and publishes a
        particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming
        bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the
        traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. For information about service
        quota, see Amazon Firehose Quota. Each PutRecordBatch request supports up to 500 records. Each record in the
        request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request.
        These limits cannot be changed. You must specify the name of the Firehose stream and the data record when using
        PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For
        example, it could be a segment from a log file, geographic location data, website clickstream data, an

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; InvalidSourceException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_record_batch(x_amz_target, request_options=request_options))

    def tag_delivery_stream(
        self, x_amz_target: XAmzTargetTagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and
        descriptions or other types of information that can help you distinguish the Firehose stream. For more
        information about tags, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management
        User Guide. Each Firehose stream can have up to 50 tags. This operation has a limit of five transactions per
        second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_delivery_stream(x_amz_target, request_options=request_options))

    def untag_delivery_stream(
        self, x_amz_target: XAmzTargetUntagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after
        this operation successfully completes. If you specify a tag that doesn't exist, the operation ignores it. This
        operation has a limit of five transactions per second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_delivery_stream(x_amz_target, request_options=request_options))

    def update_destination(
        self, x_amz_target: XAmzTargetUpdateDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified destination of the specified Firehose stream. Use this operation to change the
        destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the
        parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination).
        The update might not occur immediately. The target Firehose stream remains active while the configurations are
        updated, so data writes to the Firehose stream can continue during this process. The updated configurations are
        usually effective within a few minutes. Switching between Amazon OpenSearch Service and other services is not
        supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch
        Service destination. If the destination type is the same, Firehose merges the configuration parameters specified
        with the destination configuration that already exists on the delivery stream. If any of the parameters are not
        specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if
        EncryptionConfiguration is not specified, then the existing EncryptionConfiguration is maintained on the
        destination

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArgumentException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeliveryStreamsWithRawResponse:
        return self._with_raw_response


class AsyncDeliveryStreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeliveryStreamsWithRawResponse(client, server, auth)

    async def create_delivery_stream(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Firehose stream. By default, you can create up to 5,000 Firehose streams per Amazon Web Services
        Region. This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is
        CREATING. After the Firehose stream is created, its status is ACTIVE and it now accepts data. If the Firehose
        stream creation fails, the status transitions to CREATING_FAILED. Attempts to send data to a delivery stream
        that is not in the ACTIVE state cause an exception. To check the state of a Firehose stream, use
        DescribeDeliveryStream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and
        you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to
        delete it. A Firehose stream can be configured to receive records directly from providers using PutRecord or
        PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis
        data stream as input, set the DeliveryStreamType parameter to KinesisStreamAsSource, and provide the Kinesis
        stream Amazon Resource Name (ARN) and role ARN in the KinesisStreamSourceConfiguration parameter. To create a Fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; LimitExceededException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_delivery_stream(x_amz_target, request_options=request_options)
        )

    async def delete_delivery_stream(
        self,
        x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a Firehose stream and its data. You can delete a Firehose stream only if it is in one of the
        following states: ACTIVE, DELETING, CREATING_FAILED, or DELETING_FAILED. You can't delete a Firehose stream that
        is in the CREATING state. To check the state of a Firehose stream, use DescribeDeliveryStream.
        DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose
        stream is marked for deletion, and it goes into the DELETING state.While the Firehose stream is in the DELETING
        state, the service might continue to accept records, but it doesn't make any guarantees with respect to
        delivering the data. Therefore, as a best practice, first stop any applications that are sending records before
        you delete a Firehose stream. Removal of a Firehose stream that is in the DELETING state is a low priority
        operation for the service. A stream may remain in the DELETING state for several minutes. Therefore, as a best
        practice, applications should not wait for streams in the DELETING state to be removed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_delivery_stream(x_amz_target, request_options=request_options)
        )

    async def describe_delivery_stream(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Firehose stream and its status. For example, after your Firehose stream is created,
        call DescribeDeliveryStream to see whether the Firehose stream is ACTIVE and therefore ready for data to be sent
        to it. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke
        CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If
        the status is DELETING_FAILED, you can force deletion by invoking DeleteDeliveryStream again but with
        DeleteDeliveryStreamInput$AllowForceDelete set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_delivery_stream(x_amz_target, request_options=request_options)
        )

    async def list_delivery_streams(
        self,
        x_amz_target: XAmzTargetListDeliveryStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists your Firehose streams in alphabetical order of their names. The number of Firehose streams might be too
        large to return using a single call to ListDeliveryStreams. You can limit the number of Firehose streams
        returned, using the Limit parameter. To determine whether there are more delivery streams to list, check the
        value of HasMoreDeliveryStreams in the output. If there are more Firehose streams to list, you can request them
        by calling this operation again and setting the ExclusiveStartDeliveryStreamName parameter to the name of the
        last Firehose stream returned in the last call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_delivery_streams(x_amz_target, request_options=request_options)
        )

    async def put_record(
        self, x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream,
        use PutRecordBatch. Applications using these operations are referred to as producers. By default, each Firehose
        stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use
        PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream.
        For more information about limits and how to request an increase, see Amazon Firehose Limits. Firehose
        accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible
        that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to
        this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.
        You must specify the name of the Firehose stream and the data record when using PutRecord. The data record
        consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a
        segment from a log file, geographic location data, website clickstream data, and so on. For multi record de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; InvalidSourceException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_record(x_amz_target, request_options=request_options))

    async def put_record_batch(
        self, x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per
        producer than when writing single records. To write single data records into a Firehose stream, use PutRecord.
        Applications using these operations are referred to as producers. Firehose accumulates and publishes a
        particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming
        bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the
        traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. For information about service
        quota, see Amazon Firehose Quota. Each PutRecordBatch request supports up to 500 records. Each record in the
        request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request.
        These limits cannot be changed. You must specify the name of the Firehose stream and the data record when using
        PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For
        example, it could be a segment from a log file, geographic location data, website clickstream data, an

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; InvalidSourceException;
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_record_batch(x_amz_target, request_options=request_options))

    async def tag_delivery_stream(
        self,
        x_amz_target: XAmzTargetTagDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and
        descriptions or other types of information that can help you distinguish the Firehose stream. For more
        information about tags, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management
        User Guide. Each Firehose stream can have up to 50 tags. This operation has a limit of five transactions per
        second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_delivery_stream(x_amz_target, request_options=request_options))

    async def untag_delivery_stream(
        self,
        x_amz_target: XAmzTargetUntagDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after
        this operation successfully completes. If you specify a tag that doesn't exist, the operation ignores it. This
        operation has a limit of five transactions per second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.untag_delivery_stream(x_amz_target, request_options=request_options)
        )

    async def update_destination(
        self,
        x_amz_target: XAmzTargetUpdateDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified destination of the specified Firehose stream. Use this operation to change the
        destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the
        parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination).
        The update might not occur immediately. The target Firehose stream remains active while the configurations are
        updated, so data writes to the Firehose stream can continue during this process. The updated configurations are
        usually effective within a few minutes. Switching between Amazon OpenSearch Service and other services is not
        supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch
        Service destination. If the destination type is the same, Firehose merges the configuration parameters specified
        with the destination configuration that already exists on the delivery stream. If any of the parameters are not
        specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if
        EncryptionConfiguration is not specified, then the existing EncryptionConfiguration is maintained on the
        destination

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArgumentException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeliveryStreamsWithRawResponse:
        return self._with_raw_response


class DeliveryStreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_delivery_stream(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeliveryStreamErrorBody]:
        """Creates a Firehose stream. By default, you can create up to 5,000 Firehose streams per Amazon Web Services
        Region. This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is
        CREATING. After the Firehose stream is created, its status is ACTIVE and it now accepts data. If the Firehose
        stream creation fails, the status transitions to CREATING_FAILED. Attempts to send data to a delivery stream
        that is not in the ACTIVE state cause an exception. To check the state of a Firehose stream, use
        DescribeDeliveryStream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and
        you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to
        delete it. A Firehose stream can be configured to receive records directly from providers using PutRecord or
        PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis
        data stream as input, set the DeliveryStreamType parameter to KinesisStreamAsSource, and provide the Kinesis
        stream Amazon Resource Name (ARN) and role ARN in the KinesisStreamSourceConfiguration parameter. To create a Fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeliveryStream"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def delete_delivery_stream(
        self, x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDeliveryStreamErrorBody]:
        """Deletes a Firehose stream and its data. You can delete a Firehose stream only if it is in one of the
        following states: ACTIVE, DELETING, CREATING_FAILED, or DELETING_FAILED. You can't delete a Firehose stream that
        is in the CREATING state. To check the state of a Firehose stream, use DescribeDeliveryStream.
        DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose
        stream is marked for deletion, and it goes into the DELETING state.While the Firehose stream is in the DELETING
        state, the service might continue to accept records, but it doesn't make any guarantees with respect to
        delivering the data. Therefore, as a best practice, first stop any applications that are sending records before
        you delete a Firehose stream. Removal of a Firehose stream that is in the DELETING state is a low priority
        operation for the service. A stream may remain in the DELETING state for several minutes. Therefore, as a best
        practice, applications should not wait for streams in the DELETING state to be removed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryStream"),
            headers=[
                param[XAmzTargetDeleteDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def describe_delivery_stream(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryStreamErrorBody]:
        """Describes the specified Firehose stream and its status. For example, after your Firehose stream is created,
        call DescribeDeliveryStream to see whether the Firehose stream is ACTIVE and therefore ready for data to be sent
        to it. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke
        CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If
        the status is DELETING_FAILED, you can force deletion by invoking DeleteDeliveryStream again but with
        DeleteDeliveryStreamInput$AllowForceDelete set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryStream"),
            headers=[
                param[XAmzTargetDescribeDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def list_delivery_streams(
        self, x_amz_target: XAmzTargetListDeliveryStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Lists your Firehose streams in alphabetical order of their names. The number of Firehose streams might be too
        large to return using a single call to ListDeliveryStreams. You can limit the number of Firehose streams
        returned, using the Limit parameter. To determine whether there are more delivery streams to list, check the
        value of HasMoreDeliveryStreams in the output. If there are more Firehose streams to list, you can request them
        by calling this operation again and setting the ExclusiveStartDeliveryStreamName parameter to the name of the
        last Firehose stream returned in the last call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeliveryStreams"),
            headers=[
                param[XAmzTargetListDeliveryStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_record(
        self, x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRecordErrorBody]:
        """Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream,
        use PutRecordBatch. Applications using these operations are referred to as producers. By default, each Firehose
        stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use
        PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream.
        For more information about limits and how to request an increase, see Amazon Firehose Limits. Firehose
        accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible
        that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to
        this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.
        You must specify the name of the Firehose stream and the data record when using PutRecord. The data record
        consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a
        segment from a log file, geographic location data, website clickstream data, and so on. For multi record de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRecord"),
            headers=[
                param[XAmzTargetPutRecordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_record_error_mapper,
            request_options=request_options,
        )

    def put_record_batch(
        self, x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRecordBatchErrorBody]:
        """Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per
        producer than when writing single records. To write single data records into a Firehose stream, use PutRecord.
        Applications using these operations are referred to as producers. Firehose accumulates and publishes a
        particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming
        bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the
        traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. For information about service
        quota, see Amazon Firehose Quota. Each PutRecordBatch request supports up to 500 records. Each record in the
        request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request.
        These limits cannot be changed. You must specify the name of the Firehose stream and the data record when using
        PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For
        example, it could be a segment from a log file, geographic location data, website clickstream data, an

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRecordBatch"),
            headers=[
                param[XAmzTargetPutRecordBatchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_record_batch_error_mapper,
            request_options=request_options,
        )

    def tag_delivery_stream(
        self, x_amz_target: XAmzTargetTagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagDeliveryStreamErrorBody]:
        """Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and
        descriptions or other types of information that can help you distinguish the Firehose stream. For more
        information about tags, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management
        User Guide. Each Firehose stream can have up to 50 tags. This operation has a limit of five transactions per
        second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagDeliveryStream"),
            headers=[
                param[XAmzTargetTagDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def untag_delivery_stream(
        self, x_amz_target: XAmzTargetUntagDeliveryStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagDeliveryStreamErrorBody]:
        """Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after
        this operation successfully completes. If you specify a tag that doesn't exist, the operation ignores it. This
        operation has a limit of five transactions per second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagDeliveryStream"),
            headers=[
                param[XAmzTargetUntagDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def update_destination(
        self, x_amz_target: XAmzTargetUpdateDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDestinationErrorBody]:
        """Updates the specified destination of the specified Firehose stream. Use this operation to change the
        destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the
        parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination).
        The update might not occur immediately. The target Firehose stream remains active while the configurations are
        updated, so data writes to the Firehose stream can continue during this process. The updated configurations are
        usually effective within a few minutes. Switching between Amazon OpenSearch Service and other services is not
        supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch
        Service destination. If the destination type is the same, Firehose merges the configuration parameters specified
        with the destination configuration that already exists on the delivery stream. If any of the parameters are not
        specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if
        EncryptionConfiguration is not specified, then the existing EncryptionConfiguration is maintained on the
        destination

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDestination"),
            headers=[
                param[XAmzTargetUpdateDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_destination_error_mapper,
            request_options=request_options,
        )


class AsyncDeliveryStreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_delivery_stream(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeliveryStreamErrorBody]:
        """Creates a Firehose stream. By default, you can create up to 5,000 Firehose streams per Amazon Web Services
        Region. This is an asynchronous operation that immediately returns. The initial status of the Firehose stream is
        CREATING. After the Firehose stream is created, its status is ACTIVE and it now accepts data. If the Firehose
        stream creation fails, the status transitions to CREATING_FAILED. Attempts to send data to a delivery stream
        that is not in the ACTIVE state cause an exception. To check the state of a Firehose stream, use
        DescribeDeliveryStream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and
        you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to
        delete it. A Firehose stream can be configured to receive records directly from providers using PutRecord or
        PutRecordBatch, or it can be configured to use an existing Kinesis stream as its source. To specify a Kinesis
        data stream as input, set the DeliveryStreamType parameter to KinesisStreamAsSource, and provide the Kinesis
        stream Amazon Resource Name (ARN) and role ARN in the KinesisStreamSourceConfiguration parameter. To create a Fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeliveryStream"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_delivery_stream(
        self,
        x_amz_target: XAmzTargetDeleteDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryStreamErrorBody]:
        """Deletes a Firehose stream and its data. You can delete a Firehose stream only if it is in one of the
        following states: ACTIVE, DELETING, CREATING_FAILED, or DELETING_FAILED. You can't delete a Firehose stream that
        is in the CREATING state. To check the state of a Firehose stream, use DescribeDeliveryStream.
        DeleteDeliveryStream is an asynchronous API. When an API request to DeleteDeliveryStream succeeds, the Firehose
        stream is marked for deletion, and it goes into the DELETING state.While the Firehose stream is in the DELETING
        state, the service might continue to accept records, but it doesn't make any guarantees with respect to
        delivering the data. Therefore, as a best practice, first stop any applications that are sending records before
        you delete a Firehose stream. Removal of a Firehose stream that is in the DELETING state is a low priority
        operation for the service. A stream may remain in the DELETING state for several minutes. Therefore, as a best
        practice, applications should not wait for streams in the DELETING state to be removed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryStream"),
            headers=[
                param[XAmzTargetDeleteDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def describe_delivery_stream(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryStreamErrorBody]:
        """Describes the specified Firehose stream and its status. For example, after your Firehose stream is created,
        call DescribeDeliveryStream to see whether the Firehose stream is ACTIVE and therefore ready for data to be sent
        to it. If the status of a Firehose stream is CREATING_FAILED, this status doesn't change, and you can't invoke
        CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream operation to delete it. If
        the status is DELETING_FAILED, you can force deletion by invoking DeleteDeliveryStream again but with
        DeleteDeliveryStreamInput$AllowForceDelete set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryStream"),
            headers=[
                param[XAmzTargetDescribeDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def list_delivery_streams(
        self,
        x_amz_target: XAmzTargetListDeliveryStreamsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists your Firehose streams in alphabetical order of their names. The number of Firehose streams might be too
        large to return using a single call to ListDeliveryStreams. You can limit the number of Firehose streams
        returned, using the Limit parameter. To determine whether there are more delivery streams to list, check the
        value of HasMoreDeliveryStreams in the output. If there are more Firehose streams to list, you can request them
        by calling this operation again and setting the ExclusiveStartDeliveryStreamName parameter to the name of the
        last Firehose stream returned in the last call.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeliveryStreams"),
            headers=[
                param[XAmzTargetListDeliveryStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_record(
        self, x_amz_target: XAmzTargetPutRecordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRecordErrorBody]:
        """Writes a single data record into an Firehose stream. To write multiple data records into a Firehose stream,
        use PutRecordBatch. Applications using these operations are referred to as producers. By default, each Firehose
        stream can take in up to 2,000 transactions per second, 5,000 records per second, or 5 MB per second. If you use
        PutRecord and PutRecordBatch, the limits are an aggregate across these two operations for each Firehose stream.
        For more information about limits and how to request an increase, see Amazon Firehose Limits. Firehose
        accumulates and publishes a particular metric for a customer account in one minute intervals. It is possible
        that the bursts of incoming bytes/records ingested to a Firehose stream last only for a few seconds. Due to
        this, the actual spikes in the traffic might not be fully visible in the customer's 1 minute CloudWatch metrics.
        You must specify the name of the Firehose stream and the data record when using PutRecord. The data record
        consists of a data blob that can be up to 1,000 KiB in size, and any kind of data. For example, it can be a
        segment from a log file, geographic location data, website clickstream data, and so on. For multi record de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRecord"),
            headers=[
                param[XAmzTargetPutRecordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_record_error_mapper,
            request_options=request_options,
        )

    async def put_record_batch(
        self, x_amz_target: XAmzTargetPutRecordBatchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRecordBatchErrorBody]:
        """Writes multiple data records into a Firehose stream in a single call, which can achieve higher throughput per
        producer than when writing single records. To write single data records into a Firehose stream, use PutRecord.
        Applications using these operations are referred to as producers. Firehose accumulates and publishes a
        particular metric for a customer account in one minute intervals. It is possible that the bursts of incoming
        bytes/records ingested to a Firehose stream last only for a few seconds. Due to this, the actual spikes in the
        traffic might not be fully visible in the customer's 1 minute CloudWatch metrics. For information about service
        quota, see Amazon Firehose Quota. Each PutRecordBatch request supports up to 500 records. Each record in the
        request can be as large as 1,000 KB (before base64 encoding), up to a limit of 4 MB for the entire request.
        These limits cannot be changed. You must specify the name of the Firehose stream and the data record when using
        PutRecord. The data record consists of a data blob that can be up to 1,000 KB in size, and any kind of data. For
        example, it could be a segment from a log file, geographic location data, website clickstream data, an

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRecordBatch"),
            headers=[
                param[XAmzTargetPutRecordBatchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_record_batch_error_mapper,
            request_options=request_options,
        )

    async def tag_delivery_stream(
        self,
        x_amz_target: XAmzTargetTagDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagDeliveryStreamErrorBody]:
        """Adds or updates tags for the specified Firehose stream. A tag is a key-value pair that you can define and
        assign to Amazon Web Services resources. If you specify a tag that already exists, the tag value is replaced
        with the value that you specify in the request. Tags are metadata. For example, you can add friendly names and
        descriptions or other types of information that can help you distinguish the Firehose stream. For more
        information about tags, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management
        User Guide. Each Firehose stream can have up to 50 tags. This operation has a limit of five transactions per
        second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagDeliveryStream"),
            headers=[
                param[XAmzTargetTagDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def untag_delivery_stream(
        self,
        x_amz_target: XAmzTargetUntagDeliveryStreamOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagDeliveryStreamErrorBody]:
        """Removes tags from the specified Firehose stream. Removed tags are deleted, and you can't recover them after
        this operation successfully completes. If you specify a tag that doesn't exist, the operation ignores it. This
        operation has a limit of five transactions per second per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagDeliveryStream"),
            headers=[
                param[XAmzTargetUntagDeliveryStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def update_destination(
        self,
        x_amz_target: XAmzTargetUpdateDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDestinationErrorBody]:
        """Updates the specified destination of the specified Firehose stream. Use this operation to change the
        destination type (for example, to replace the Amazon S3 destination with Amazon Redshift) or change the
        parameters associated with a destination (for example, to change the bucket name of the Amazon S3 destination).
        The update might not occur immediately. The target Firehose stream remains active while the configurations are
        updated, so data writes to the Firehose stream can continue during this process. The updated configurations are
        usually effective within a few minutes. Switching between Amazon OpenSearch Service and other services is not
        supported. For an Amazon OpenSearch Service destination, you can only update to another Amazon OpenSearch
        Service destination. If the destination type is the same, Firehose merges the configuration parameters specified
        with the destination configuration that already exists on the delivery stream. If any of the parameters are not
        specified in the call, the existing values are retained. For example, in the Amazon S3 destination, if
        EncryptionConfiguration is not specified, then the existing EncryptionConfiguration is maintained on the
        destination

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDestination"),
            headers=[
                param[XAmzTargetUpdateDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_destination_error_mapper,
            request_options=request_options,
        )
