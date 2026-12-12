#include <mach-o/fat.h>
_Static_assert(sizeof(struct fat_header) == 8, "fat_header layout");
_Static_assert(sizeof(struct fat_arch) == 20, "fat_arch layout");
_Static_assert(sizeof(struct fat_arch_64) == 32, "fat_arch_64 layout");
_Static_assert(FAT_MAGIC == 0xcafebabeU, "FAT_MAGIC");
_Static_assert(FAT_MAGIC_64 == 0xcafebabfU, "FAT_MAGIC_64");
