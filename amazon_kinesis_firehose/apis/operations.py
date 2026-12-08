from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.list_tags_for_delivery_stream_error import (
    ListTagsForDeliveryStreamErrorBody,
    list_tags_for_delivery_stream_error_mapper,
)
from ..errors.start_delivery_stream_encryption_error import (
    StartDeliveryStreamEncryptionErrorBody,
    start_delivery_stream_encryption_error_mapper,
)
from ..errors.stop_delivery_stream_encryption_error import (
    StopDeliveryStreamEncryptionErrorBody,
    stop_delivery_stream_encryption_error_mapper,
)
from ..models.enums.x_amz_target_amazon_kinesis_firehose_operations_api import (
    XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr,
)
from ..models.enums.x_amz_target_start_delivery_stream_encryption import XAmzTargetStartDeliveryStreamEncryptionOrStr
from ..models.enums.x_amz_target_stop_delivery_stream_encryption import XAmzTargetStopDeliveryStreamEncryptionOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def list_tags_for_delivery_stream(
        self,
        x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second
        per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_delivery_stream(x_amz_target, request_options=request_options)
        )

    def start_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to ENABLING, and then
        to ENABLED. The encryption status of a Firehose stream is the Status property in
        DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to ENABLING_FAILED.
        You can continue to read and write data to your Firehose stream while the encryption status is ENABLING, but the
        data is not encrypted. It can take up to 5 seconds after the encryption status changes to ENABLED before all
        records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was
        encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted,
        respectively. To check the encryption status of a Firehose stream, use DescribeDeliveryStream. Even if
        encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the
        ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type
        CUSTOMER_MANAGED_CMK, Firehose

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; LimitExceededException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_delivery_stream_encryption(x_amz_target, request_options=request_options)
        )

    def stop_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to DISABLING, and then
        to DISABLED. You can continue to read and write data to your stream while its status is DISABLING. It can take
        up to 5 seconds after the encryption status changes to DISABLED before all records written to the Firehose
        stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted,
        check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check
        the encryption state of a Firehose stream, use DescribeDeliveryStream. If SSE is enabled using a customer
        managed CMK and then you invoke StopDeliveryStreamEncryption, Firehose schedules the related KMS grant for
        retirement and then retires it after it ensures that it is finished delivering records to the destination. The
        StartDeliveryStreamEncryption and StopDeliveryStreamEncryption operations have a combined limit of 25 calls per
        Firehose stream per 24 hours. For example, you reach the limit if you call StartDeliveryStreamEncryption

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
            self._with_raw_response.stop_delivery_stream_encryption(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def list_tags_for_delivery_stream(
        self,
        x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second
        per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_delivery_stream(x_amz_target, request_options=request_options)
        )

    async def start_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to ENABLING, and then
        to ENABLED. The encryption status of a Firehose stream is the Status property in
        DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to ENABLING_FAILED.
        You can continue to read and write data to your Firehose stream while the encryption status is ENABLING, but the
        data is not encrypted. It can take up to 5 seconds after the encryption status changes to ENABLED before all
        records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was
        encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted,
        respectively. To check the encryption status of a Firehose stream, use DescribeDeliveryStream. Even if
        encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the
        ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type
        CUSTOMER_MANAGED_CMK, Firehose

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArgumentException; InvalidKMSResourceException; LimitExceededException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_delivery_stream_encryption(
                x_amz_target, request_options=request_options
            ),
        )

    async def stop_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to DISABLING, and then
        to DISABLED. You can continue to read and write data to your stream while its status is DISABLING. It can take
        up to 5 seconds after the encryption status changes to DISABLED before all records written to the Firehose
        stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted,
        check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check
        the encryption state of a Firehose stream, use DescribeDeliveryStream. If SSE is enabled using a customer
        managed CMK and then you invoke StopDeliveryStreamEncryption, Firehose schedules the related KMS grant for
        retirement and then retires it after it ensures that it is finished delivering records to the destination. The
        StartDeliveryStreamEncryption and StopDeliveryStreamEncryption operations have a combined limit of 25 calls per
        Firehose stream per 24 hours. For example, you reach the limit if you call StartDeliveryStreamEncryption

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
            await self._with_raw_response.stop_delivery_stream_encryption(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_delivery_stream(
        self,
        x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForDeliveryStreamErrorBody]:
        """Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second
        per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForDeliveryStream"),
            headers=[
                param[XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_delivery_stream_error_mapper,
            request_options=request_options,
        )

    def start_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDeliveryStreamEncryptionErrorBody]:
        """Enables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to ENABLING, and then
        to ENABLED. The encryption status of a Firehose stream is the Status property in
        DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to ENABLING_FAILED.
        You can continue to read and write data to your Firehose stream while the encryption status is ENABLING, but the
        data is not encrypted. It can take up to 5 seconds after the encryption status changes to ENABLED before all
        records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was
        encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted,
        respectively. To check the encryption status of a Firehose stream, use DescribeDeliveryStream. Even if
        encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the
        ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type
        CUSTOMER_MANAGED_CMK, Firehose

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDeliveryStreamEncryption"),
            headers=[
                param[XAmzTargetStartDeliveryStreamEncryptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_delivery_stream_encryption_error_mapper,
            request_options=request_options,
        )

    def stop_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDeliveryStreamEncryptionErrorBody]:
        """Disables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to DISABLING, and then
        to DISABLED. You can continue to read and write data to your stream while its status is DISABLING. It can take
        up to 5 seconds after the encryption status changes to DISABLED before all records written to the Firehose
        stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted,
        check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check
        the encryption state of a Firehose stream, use DescribeDeliveryStream. If SSE is enabled using a customer
        managed CMK and then you invoke StopDeliveryStreamEncryption, Firehose schedules the related KMS grant for
        retirement and then retires it after it ensures that it is finished delivering records to the destination. The
        StartDeliveryStreamEncryption and StopDeliveryStreamEncryption operations have a combined limit of 25 calls per
        Firehose stream per 24 hours. For example, you reach the limit if you call StartDeliveryStreamEncryption

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDeliveryStreamEncryption"),
            headers=[
                param[XAmzTargetStopDeliveryStreamEncryptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_delivery_stream_encryption_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_delivery_stream(
        self,
        x_amz_target: XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForDeliveryStreamErrorBody]:
        """Lists the tags for the specified Firehose stream. This operation has a limit of five transactions per second
        per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForDeliveryStream"),
            headers=[
                param[XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_delivery_stream_error_mapper,
            request_options=request_options,
        )

    async def start_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStartDeliveryStreamEncryptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDeliveryStreamEncryptionErrorBody]:
        """Enables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to ENABLING, and then
        to ENABLED. The encryption status of a Firehose stream is the Status property in
        DeliveryStreamEncryptionConfiguration. If the operation fails, the encryption status changes to ENABLING_FAILED.
        You can continue to read and write data to your Firehose stream while the encryption status is ENABLING, but the
        data is not encrypted. It can take up to 5 seconds after the encryption status changes to ENABLED before all
        records written to the Firehose stream are encrypted. To find out whether a record or a batch of records was
        encrypted, check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted,
        respectively. To check the encryption status of a Firehose stream, use DescribeDeliveryStream. Even if
        encryption is currently enabled for a Firehose stream, you can still invoke this operation on it to change the
        ARN of the CMK or both its type and ARN. If you invoke this method to change the CMK, and the old CMK is of type
        CUSTOMER_MANAGED_CMK, Firehose

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDeliveryStreamEncryption"),
            headers=[
                param[XAmzTargetStartDeliveryStreamEncryptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_delivery_stream_encryption_error_mapper,
            request_options=request_options,
        )

    async def stop_delivery_stream_encryption(
        self,
        x_amz_target: XAmzTargetStopDeliveryStreamEncryptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDeliveryStreamEncryptionErrorBody]:
        """Disables server-side encryption (SSE) for the Firehose stream. This operation is asynchronous. It returns
        immediately. When you invoke it, Firehose first sets the encryption status of the stream to DISABLING, and then
        to DISABLED. You can continue to read and write data to your stream while its status is DISABLING. It can take
        up to 5 seconds after the encryption status changes to DISABLED before all records written to the Firehose
        stream are no longer subject to encryption. To find out whether a record or a batch of records was encrypted,
        check the response elements PutRecordOutput$Encrypted and PutRecordBatchOutput$Encrypted, respectively. To check
        the encryption state of a Firehose stream, use DescribeDeliveryStream. If SSE is enabled using a customer
        managed CMK and then you invoke StopDeliveryStreamEncryption, Firehose schedules the related KMS grant for
        retirement and then retires it after it ensures that it is finished delivering records to the destination. The
        StartDeliveryStreamEncryption and StopDeliveryStreamEncryption operations have a combined limit of 25 calls per
        Firehose stream per 24 hours. For example, you reach the limit if you call StartDeliveryStreamEncryption

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDeliveryStreamEncryption"),
            headers=[
                param[XAmzTargetStopDeliveryStreamEncryptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_delivery_stream_encryption_error_mapper,
            request_options=request_options,
        )
