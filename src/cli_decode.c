#include "arinc429.h"
#include <errno.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <hex_or_uint32_word>\n", argv[0]);
        return 2;
    }

    errno = 0;
    char *endptr = NULL;
    unsigned long long parsed = strtoull(argv[1], &endptr, 0);
    if (errno != 0 || endptr == argv[1] || *endptr != '\0' || parsed > 0xFFFFFFFFULL) {
        fprintf(stderr, "Error: invalid 32-bit word '%s'\n", argv[1]);
        return 3;
    }

    arinc429_word_t decoded;
    arinc429_status_t status = arinc429_decode((uint32_t)parsed, &decoded);
    if (status != ARINC429_OK) {
        fprintf(stderr, "Error: decode failed with status %d\n", (int)status);
        return 1;
    }

    printf(
        "{\"raw_word\":%" PRIu32 ",\"label\":%" PRIu8 ",\"sdi\":%" PRIu8
        ",\"data\":%" PRIu32 ",\"ssm\":%" PRIu8 ",\"parity_bit\":%" PRIu8
        ",\"parity_valid\":%s}\n",
        decoded.raw_word,
        decoded.label,
        decoded.sdi,
        decoded.data,
        decoded.ssm,
        decoded.parity_bit,
        decoded.parity_valid ? "true" : "false"
    );
    return 0;
}
